#!/usr/bin/env node
'use strict';

// Static, offline rendering using Mol*'s public HeadlessPluginContext API.
// Upstream example: https://github.com/molstar/molstar/blob/v5.12.0/src/examples/image-renderer/index.ts
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const gl = require('gl');
const pngjs = require('pngjs');
const jpegjs = require('jpeg-js');
const { HeadlessPluginContext } = require('molstar/lib/commonjs/mol-plugin/headless-plugin-context');
const { DefaultPluginSpec } = require('molstar/lib/commonjs/mol-plugin/spec');
const { defaultCanvas3DParams } = require('molstar/lib/commonjs/mol-plugin/util/headless-screenshot');
const { RawData, ParseCif } = require('molstar/lib/commonjs/mol-plugin-state/transforms/data');
const { TrajectoryFromMmCif, ModelFromTrajectory, StructureFromModel, StructureComponent } = require('molstar/lib/commonjs/mol-plugin-state/transforms/model');
const { StructureRepresentation3D } = require('molstar/lib/commonjs/mol-plugin-state/transforms/representation');
const { StructureElement, StructureProperties, Unit } = require('molstar/lib/commonjs/mol-model/structure');
const { BondType } = require('molstar/lib/commonjs/mol-model/structure/model/types');
const { StructConn } = require('molstar/lib/commonjs/mol-model-formats/structure/property/bonds/struct_conn');
const { MolScriptBuilder: MS } = require('molstar/lib/commonjs/mol-script/language/builder');
const { SortedArray } = require('molstar/lib/commonjs/mol-data/int');
const { Vec3 } = require('molstar/lib/commonjs/mol-math/linear-algebra');
const { setFSModule } = require('molstar/lib/commonjs/mol-util/data-source');
const { setCanvasModule } = require('molstar/lib/commonjs/mol-geo/geometry/text/font-atlas');

setFSModule(fs);
setCanvasModule(require('canvas'));
const sha256 = data => crypto.createHash('sha256').update(data).digest('hex');
const fileHash = filename => sha256(fs.readFileSync(filename));

function color(value) {
    assert.equal(typeof value, 'string', 'Colors must be #RRGGBB strings');
    assert.match(value, /^#[0-9a-fA-F]{6}$/);
    return Number.parseInt(value.slice(1), 16);
}
function vector(value, name) {
    assert(Array.isArray(value) && value.length === 3 && value.every(Number.isFinite), `${name} must contain 3 finite numbers`);
    return [...value];
}
function number(value, name, min, max) {
    assert(Number.isFinite(value) && value >= min && value <= max, `${name} must be in [${min}, ${max}]`);
    return value;
}
function selectionExpression(selection) {
    if (selection === 'all') return MS.struct.generator.all();
    assert(Array.isArray(selection) && selection.length > 0, 'A selection must be "all" or a nonempty array of label-ID clauses');
    const queries = selection.map(clause => {
        assert(clause && typeof clause === 'object' && !Array.isArray(clause));
        for (const key of Object.keys(clause)) assert(['chain', 'residues', 'atoms'].includes(key), `Unknown selection field: ${key}`);
        assert(typeof clause.chain === 'string' && clause.chain.length > 0, 'Each selection clause requires a label chain ID');
        const tests = { 'chain-test': MS.core.rel.eq([MS.struct.atomProperty.macromolecular.label_asym_id(), clause.chain]) };
        if (clause.residues !== undefined) {
            assert(Array.isArray(clause.residues) && clause.residues.length > 0 && clause.residues.every(v => Number.isInteger(v) && v > 0), 'residues requires positive label_seq_id integers');
            tests['residue-test'] = MS.core.set.has([MS.set(...clause.residues), MS.struct.atomProperty.macromolecular.label_seq_id()]);
        }
        if (clause.atoms !== undefined) {
            assert(Array.isArray(clause.atoms) && clause.atoms.length > 0 && clause.atoms.every(v => typeof v === 'string' && v.length), 'atoms requires label_atom_id strings');
            tests['atom-test'] = MS.core.set.has([MS.set(...clause.atoms), MS.struct.atomProperty.macromolecular.label_atom_id()]);
        }
        return MS.struct.generator.atomGroups(tests);
    });
    return queries.length === 1 ? queries[0] : MS.struct.combinator.merge(queries);
}
function lociFor(structure, selection, context) {
    const loci = StructureElement.Loci.fromExpression(structure, selectionExpression(selection));
    assert(!StructureElement.Loci.isEmpty(loci), `Empty selection: ${context}`);
    return loci;
}
function atomFor(structure, selection, context) {
    const loci = lociFor(structure, selection, context);
    assert.equal(StructureElement.Loci.size(loci), 1, `${context} must resolve to exactly one atom`);
    const location = StructureElement.Loci.getFirstLocation(loci);
    assert(Unit.isAtomic(location.unit), `${context} must resolve to an atomic location`);
    return { loci, location, position: location.unit.conformation.position(location.element, Vec3()) };
}
function describeAtom(location) {
    const hierarchy = location.unit.model.atomicHierarchy;
    const residueIndex = hierarchy.residueAtomSegments.index[location.element];
    return {
        chain: StructureProperties.chain.label_asym_id(location),
        residue: hierarchy.residues.label_seq_id.valueKind(residueIndex) === 0 ? StructureProperties.residue.label_seq_id(location) : null,
        component: StructureProperties.atom.label_comp_id(location),
        atom: StructureProperties.atom.label_atom_id(location),
        element: StructureProperties.atom.type_symbol(location),
        position: Array.from(location.unit.conformation.position(location.element, Vec3())),
    };
}
function findBond(structure, model, atomA, atomB) {
    for (const unitA of structure.units) {
        if (!Unit.isAtomic(unitA) || unitA.model !== model) continue;
        const indexA = SortedArray.indexOf(unitA.elements, atomA);
        if (indexA < 0) continue;
        for (const unitB of structure.units) {
            if (!Unit.isAtomic(unitB) || unitB.model !== model) continue;
            const indexB = SortedArray.indexOf(unitB.elements, atomB);
            if (indexB < 0) continue;
            if (unitA.id === unitB.id) {
                const graph = unitA.bonds;
                for (let edge = graph.offset[indexA]; edge < graph.offset[indexA + 1]; edge++) {
                    if (graph.b[edge] === indexB) return { kind: 'intra-unit', order: graph.edgeProps.order[edge], flags: graph.edgeProps.flags[edge] };
                }
            } else {
                const edge = structure.interUnitBonds.edges.find(e =>
                    (e.unitA === unitA.id && e.indexA === indexA && e.unitB === unitB.id && e.indexB === indexB) ||
                    (e.unitB === unitA.id && e.indexB === indexA && e.unitA === unitB.id && e.indexA === indexB));
                if (edge) return { kind: 'inter-unit', order: edge.props.order, flags: edge.props.flag };
            }
        }
    }
    return null;
}
function locationForIndex(structure, model, element) {
    const unit = structure.units.find(u => Unit.isAtomic(u) && u.model === model && SortedArray.indexOf(u.elements, element) >= 0);
    assert(unit, `CIF atom index ${element} is absent from the first model structure`);
    return StructureElement.Location.create(structure, unit, element);
}
function auditCifBonds(structure) {
    const model = structure.models[0];
    const conn = StructConn.Provider.get(model);
    if (!conn) return { declaredRows: 0, resolvedRows: 0, covalent: [] };
    const resolvedRows = new Set(conn.entries.map(e => e.rowIndex));
    const covalent = [];
    for (let row = 0; row < conn.data._rowCount; row++) {
        if (['covale', 'disulf'].includes(conn.data.conn_type_id.value(row))) {
            assert(resolvedRows.has(row), `Mol* could not resolve CIF covalent link ${conn.data.id.value(row)}`);
        }
    }
    for (const entry of conn.entries) {
        if (!(entry.flags & BondType.Flag.Covalent)) continue;
        const a = describeAtom(locationForIndex(structure, model, entry.partnerA.atomIndex));
        const b = describeAtom(locationForIndex(structure, model, entry.partnerB.atomIndex));
        const graph = findBond(structure, model, entry.partnerA.atomIndex, entry.partnerB.atomIndex);
        assert(graph, `CIF covalent link ${conn.data.id.value(entry.rowIndex)} is absent from Mol*'s bond graph`);
        assert(graph.flags & BondType.Flag.Covalent, `CIF link ${entry.rowIndex} lost its covalent flag`);
        assert.equal(graph.order, entry.order, `CIF link ${entry.rowIndex} changed bond order`);
        covalent.push({ id: conn.data.id.value(entry.rowIndex), a, b, distanceAngstrom: Vec3.distance(a.position, b.position), graph });
    }
    return { declaredRows: conn.data._rowCount, resolvedRows: conn.entries.length, covalent };
}
function chainPalette(structure, mapping, fallback) {
    assert(mapping && typeof mapping === 'object' && !Array.isArray(mapping));
    const chains = Array.from(structure.models[0].properties.structAsymMap.keys());
    for (const key of Object.keys(mapping)) assert(chains.includes(key), `Unknown label chain in color map: ${key}`);
    return {
        asymId: 'label',
        palette: { name: 'colors', params: { list: { kind: 'set', colors: chains.map(id => color(mapping[id] ?? fallback)) } } },
    };
}
function colorTheme(spec, structure) {
    assert(spec && typeof spec === 'object', 'Each layer requires a color object');
    if (spec.mode === 'uniform') return { name: 'uniform', params: { value: color(spec.value) } };
    if (spec.mode === 'chain') return { name: 'chain-id', params: chainPalette(structure, spec.byChain, spec.fallback ?? '#909090') };
    assert.equal(spec.mode, 'element', 'Color mode must be uniform, chain, or element');
    assert(!(spec.carbon && spec.carbonByChain), 'Choose carbon or carbonByChain');
    const carbonColor = spec.carbonByChain
        ? { name: 'chain-id', params: chainPalette(structure, spec.carbonByChain, '#909090') }
        : spec.carbon ? { name: 'uniform', params: { value: color(spec.carbon) } } : { name: 'element-symbol', params: {} };
    return { name: 'element-symbol', params: { carbonColor, saturation: 0, lightness: 0, colors: { name: 'default', params: {} } } };
}
function labelParams(spec) {
    const params = { ...(spec.params ?? {}) };
    if (spec.color !== undefined) params.textColor = color(spec.color);
    return params;
}
function packageVersions() {
    return Object.fromEntries(['molstar', 'gl', 'canvas', 'pngjs', 'jpeg-js'].map(name => [name, require(`${name}/package.json`).version]));
}

async function main() {
    const [inputArg, sceneArg, outputArg, ...extra] = process.argv.slice(2);
    if (!inputArg || !sceneArg || !outputArg || extra.length) throw new Error('Usage: render.cjs INPUT.cif SCENE.json OUT.png');
    const input = path.resolve(inputArg), scenePath = path.resolve(sceneArg), output = path.resolve(outputArg);
    assert.equal(path.extname(output).toLowerCase(), '.png', 'Output must end in .png');
    assert(output !== input && output !== scenePath, 'Output may not overwrite an input');
    const sceneBytes = fs.readFileSync(scenePath), cifBytes = fs.readFileSync(input);
    const scene = JSON.parse(sceneBytes.toString('utf8'));
    const width = number(scene.width ?? 1200, 'width', 64, 4096), height = number(scene.height ?? 900, 'height', 64, 4096);
    assert(Number.isInteger(width) && Number.isInteger(height));
    assert(!scene.background || scene.background.toLowerCase() === '#ffffff', 'This renderer uses a white background');
    assert(Array.isArray(scene.layers) && scene.layers.length > 0, 'scene.layers must not be empty');
    assert.equal(new Set(scene.layers.map(l => l.id)).size, scene.layers.length, 'Layer IDs must be unique');
    fs.mkdirSync(path.dirname(output), { recursive: true });
    const stem = output.slice(0, -4), snapshotPath = `${stem}.molj`, provenancePath = `${stem}.provenance.json`;
    let glContext;
    const createGL = (w, h, attributes) => {
        glContext = gl(w, h, attributes);
        assert(glContext, 'headless-gl returned no context; run inside the provided Xvfb/Mesa container');
        return glContext;
    };
    const canvas = defaultCanvas3DParams();
    canvas.renderer = { ...canvas.renderer, backgroundColor: 0xffffff };
    canvas.cameraFog = { name: 'off', params: {} };
    const plugin = new HeadlessPluginContext({ gl: createGL, pngjs, 'jpeg-js': jpegjs }, DefaultPluginSpec(), { width, height }, { canvas });
    try {
        await plugin.init();
        const load = plugin.build();
        const structureBuilder = load.toRoot()
            .apply(RawData, { data: cifBytes.toString('utf8'), label: path.basename(input) })
            .apply(ParseCif)
            .apply(TrajectoryFromMmCif)
            .apply(ModelFromTrajectory, { modelIndex: 0 })
            .apply(StructureFromModel, { type: { name: 'model', params: {} } });
        await load.commit();
        const structure = structureBuilder.selector.obj.data;
        assert.equal(structure.models.length, 1, 'Rendering uses the first CIF model');
        const cifBondAudit = auditCifBonds(structure);
        const layers = new Map();
        const draw = plugin.build();
        for (const layer of scene.layers) {
            assert(typeof layer.id === 'string' && layer.id.length > 0, 'Each layer requires an ID');
            assert(['cartoon', 'ball-and-stick'].includes(layer.representation), 'Representation must be cartoon or ball-and-stick');
            const loci = lociFor(structure, layer.selection, layer.id);
            const params = { ...(layer.params ?? {}) };
            if (layer.representation === 'ball-and-stick') {
                params.visuals ??= ['element-sphere', 'intra-bond', 'inter-bond'];
            }
            const component = draw.to(structureBuilder.ref).apply(StructureComponent, {
                type: { name: 'expression', params: selectionExpression(layer.selection) },
                label: layer.id, nullIfEmpty: true,
            });
            component.apply(StructureRepresentation3D, {
                type: { name: layer.representation, params },
                colorTheme: colorTheme(layer.color, structure),
                sizeTheme: { name: 'physical', params: {} },
            });
            layers.set(layer.id, { component, loci, spec: layer, params });
        }
        await draw.commit();
        const layerAudit = [];
        for (const [id, layer] of layers) {
            assert(layer.component.selector.obj, `Layer failed: ${id}`);
            const data = layer.component.selector.obj.data;
            assert.equal(data.elementCount, StructureElement.Loci.size(layer.loci), `Layer atom count changed: ${id}`);
            const uniqueInterBonds = new Set(data.interUnitBonds.edges.map(edge =>
                [`${edge.unitA}:${edge.indexA}`, `${edge.unitB}:${edge.indexB}`].sort().join('--')));
            layerAudit.push({
                id, representation: layer.spec.representation, atomCount: data.elementCount,
                interUnitDirectedEdgeCount: data.interUnitBonds.edgeCount,
                interUnitUniqueBondCount: uniqueInterBonds.size,
            });
        }
        const requiredBonds = [];
        for (const required of scene.requiredBonds ?? []) {
            const a = atomFor(structure, required.a, `bond ${required.id}: a`);
            const b = atomFor(structure, required.b, `bond ${required.id}: b`);
            assert.equal(a.location.unit.model, b.location.unit.model);
            const layer = layers.get(required.layer);
            assert(layer && layer.spec.representation === 'ball-and-stick', `Required bond ${required.id} needs a sticks layer`);
            const graph = findBond(layer.component.selector.obj.data, a.location.unit.model, a.location.element, b.location.element);
            assert(graph && graph.flags & BondType.Flag.Covalent, `Required bond ${required.id} is absent from layer ${required.layer}`);
            assert(layer.params.visuals.includes(graph.kind === 'inter-unit' ? 'inter-bond' : 'intra-bond'), `Required bond ${required.id} has its visual disabled`);
            const authored = cifBondAudit.covalent.some(e =>
                (e.a.chain === describeAtom(a.location).chain && e.a.atom === describeAtom(a.location).atom && e.a.residue === describeAtom(a.location).residue && e.b.chain === describeAtom(b.location).chain && e.b.atom === describeAtom(b.location).atom && e.b.residue === describeAtom(b.location).residue) ||
                (e.b.chain === describeAtom(a.location).chain && e.b.atom === describeAtom(a.location).atom && e.b.residue === describeAtom(a.location).residue && e.a.chain === describeAtom(b.location).chain && e.a.atom === describeAtom(b.location).atom && e.a.residue === describeAtom(b.location).residue));
            assert(authored, `Required bond ${required.id} is not declared in CIF struct_conn`);
            requiredBonds.push({ id: required.id, layer: required.layer, a: describeAtom(a.location), b: describeAtom(b.location), distanceAngstrom: Vec3.distance(a.position, b.position), graph });
        }
        const measurements = [];
        for (const measurement of scene.measurements ?? []) {
            const a = atomFor(structure, measurement.a, 'distance a');
            const b = atomFor(structure, measurement.b, 'distance b');
            const distanceAngstrom = Vec3.distance(a.position, b.position);
            const visualParams = labelParams(measurement);
            assert(!('customText' in visualParams), 'Distance labels derive their value from CIF atoms; use label for an optional prefix');
            assert(!('unitLabel' in visualParams) || visualParams.unitLabel === 'Å', 'Distance units are angstroms');
            const result = await plugin.managers.structure.measurement.addDistance(a.loci, b.loci, {
                visualParams: { ...visualParams, unitLabel: 'Å' },
                customText: measurement.label ? `${measurement.label} ${distanceAngstrom.toFixed(2)} Å` : '',
            });
            assert(result, 'Mol* could not create the distance representation');
            measurements.push({ a: describeAtom(a.location), b: describeAtom(b.location), distanceAngstrom });
        }
        for (const label of scene.labels ?? []) {
            assert(typeof label.text === 'string' && label.text.length, 'Labels require text');
            const result = await plugin.managers.structure.measurement.addLabel(lociFor(structure, label.selection, 'label'), {
                visualParams: { ...labelParams(label), customText: label.text },
            });
            assert(result, 'Mol* could not create the label representation');
        }
        plugin.canvas3d.commit(true);
        const camera = scene.camera ?? {};
        const focus = lociFor(structure, camera.focus ?? 'all', 'camera focus');
        const sphere = StructureElement.Loci.getBoundary(focus).sphere;
        const radius = number(camera.radius ?? sphere.radius * (camera.padding ?? 1.15), 'camera radius', 0.01, 100000);
        const direction = vector(camera.direction ?? [0, 0, -1], 'camera.direction');
        const up = vector(camera.up ?? [0, 1, 0], 'camera.up');
        assert(Vec3.magnitude(direction) > 0 && Vec3.magnitude(up) > 0 && Vec3.magnitude(Vec3.cross(Vec3(), direction, up)) > 1e-8, 'Camera direction/up must be nonzero and nonparallel');
        const snapshot = plugin.canvas3d.camera.getInvariantFocus(sphere.center, radius, up, direction);
        if (camera.position || camera.target) {
            assert(camera.position && camera.target, 'Explicit camera requires both position and target');
            snapshot.position = vector(camera.position, 'camera.position');
            snapshot.target = vector(camera.target, 'camera.target');
            snapshot.up = up;
            assert(Vec3.distance(snapshot.position, snapshot.target) > 0, 'Camera position and target must differ');
            assert(Vec3.magnitude(Vec3.cross(Vec3(), Vec3.sub(Vec3(), snapshot.target, snapshot.position), up)) > 1e-8, 'Camera up must not be parallel to the view');
        }
        snapshot.radiusMax = Math.max(radius, structure.boundary.sphere.radius * 2);
        plugin.canvas3d.camera.setState(snapshot, 0);
        plugin.canvas3d.camera.update();
        await plugin.saveImage(output, { width, height });
        await plugin.saveStateSnapshot(snapshotPath);
        assert(fs.statSync(output).size > 100 && fs.statSync(snapshotPath).size > 100, 'Image/state export did not complete');
        const debugInfo = glContext.getExtension('WEBGL_debug_renderer_info');
        const provenance = {
            generatedAt: new Date().toISOString(),
            renderer: 'Mol* HeadlessPluginContext; static export; CIF coordinates unmodified',
            input: { file: input, sha256: sha256(cifBytes), modelIndex: 0, atomCount: structure.elementCount },
            scene: { file: scenePath, sha256: sha256(sceneBytes), width, height },
            packages: packageVersions(), node: process.version, platform: process.platform, architecture: process.arch,
            gl: {
                version: glContext.getParameter(glContext.VERSION),
                shadingLanguageVersion: glContext.getParameter(glContext.SHADING_LANGUAGE_VERSION),
                vendor: glContext.getParameter(glContext.VENDOR), renderer: glContext.getParameter(glContext.RENDERER),
                unmaskedVendor: debugInfo ? glContext.getParameter(debugInfo.UNMASKED_VENDOR_WEBGL) : null,
                unmaskedRenderer: debugInfo ? glContext.getParameter(debugInfo.UNMASKED_RENDERER_WEBGL) : null,
            },
            container: {
                imageId: process.env.RENDER_IMAGE_ID ?? null,
                repoDigests: JSON.parse(process.env.RENDER_IMAGE_REPO_DIGESTS ?? '[]'),
                baseImageDigest: 'sha256:048ed02c5fd52e86fda6fbd2f6a76cf0d4492fd6c6fee9e2c463ed5108da0e34',
                limits: process.env.RENDER_LIMITS ? JSON.parse(process.env.RENDER_LIMITS) : null,
            },
            source: { rendererSha256: fileHash(__filename), lockSha256: fileHash(path.join(__dirname, 'package-lock.json')) },
            camera: plugin.canvas3d.camera.getSnapshot(), layers: layerAudit, cifBonds: cifBondAudit, requiredBonds, measurements,
            outputs: { image: { file: output, sha256: fileHash(output) }, state: { file: snapshotPath, sha256: fileHash(snapshotPath) } },
        };
        fs.writeFileSync(provenancePath, JSON.stringify(provenance, null, 2) + '\n');
        console.log(JSON.stringify({ output, state: snapshotPath, provenance: provenancePath, atoms: structure.elementCount, cifCovalentBonds: cifBondAudit.covalent.length, requiredBonds: requiredBonds.length, measurements: measurements.length }));
    } finally {
        await plugin.clear();
        plugin.dispose();
    }
}
main().catch(error => { console.error(error.stack ?? error); process.exitCode = 1; });
