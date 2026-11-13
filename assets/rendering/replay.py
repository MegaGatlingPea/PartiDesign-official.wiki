#!/usr/bin/env python3
"""Replay a recorded Mol* scene using public Wiki CIFs and Docker."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import struct
import subprocess

BUNDLE = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def relative_file(root, name):
    part = PurePosixPath(name)
    if part.is_absolute() or '..' in part.parts:
        raise ValueError('Manifest paths must be relative: ' + name)
    result = root.joinpath(*part.parts)
    if not result.is_file():
        raise ValueError('Missing file: ' + name)
    return result


def checked_view(wiki, view):
    source = relative_file(wiki, view['sourceCif'])
    scene = relative_file(BUNDLE, view['scene'])
    if digest(source) != view['sourceSha256']:
        raise ValueError('Source SHA-256 mismatch: ' + view['sourceCif'])
    if digest(scene) != view['sceneSha256']:
        raise ValueError('Scene SHA-256 mismatch: ' + view['scene'])
    return source, scene


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('wiki_root', type=Path)
    parser.add_argument('view_id', nargs='?')
    parser.add_argument('output_root', nargs='?', type=Path)
    parser.add_argument('--check', action='store_true', help='Verify all recorded source and scene hashes')
    args = parser.parse_args()
    wiki = args.wiki_root.resolve(strict=True)
    manifest = json.loads((BUNDLE / 'manifest.json').read_text())
    for name, expected in manifest['bundleFiles'].items():
        if digest(relative_file(BUNDLE, name)) != expected:
            raise ValueError('Bundle SHA-256 mismatch: ' + name)
    if args.check:
        for view in manifest['views']:
            checked_view(wiki, view)
        print(json.dumps({'result': 'PASS', 'verifiedViews': len(manifest['views']),
                          'uniqueSourceCifs': len({v['sourceCif'] for v in manifest['views']})}, indent=2))
        return
    if args.view_id is None or args.output_root is None:
        parser.error('Supply WIKI_ROOT VIEW_ID NEW_OUTPUT_ROOT, or WIKI_ROOT --check')
    matches = [v for v in manifest['views'] if v['id'] == args.view_id]
    if len(matches) != 1:
        parser.error('Unknown view ID: ' + args.view_id)
    view = matches[0]
    source, scene = checked_view(wiki, view)
    output = args.output_root.resolve()
    output.mkdir(parents=True, exist_ok=False)
    png = output / (view['id'] + '.png')
    with (output / 'render.log').open('w') as log:
        subprocess.run(['bash', str(BUNDLE / 'run-render.sh'), str(source), str(scene), str(png)],
                       check=True, stdout=log, stderr=subprocess.STDOUT, env=os.environ.copy())
    data = png.read_bytes()
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        raise ValueError('Renderer output is not a PNG')
    dimensions = list(struct.unpack('>II', data[16:24]))
    if dimensions != view['dimensions']:
        raise ValueError('PNG dimensions differ from the recorded scene')
    provenance_path = png.with_suffix('.provenance.json')
    state = png.with_suffix('.molj')
    provenance = json.loads(provenance_path.read_text())
    for actual, expected, label in [
        (provenance['input']['sha256'], view['sourceSha256'], 'input'),
        (provenance['scene']['sha256'], view['sceneSha256'], 'scene'),
        (provenance['outputs']['image']['sha256'], digest(png), 'PNG'),
        (provenance['outputs']['state']['sha256'], digest(state), 'state'),
        (provenance['source']['rendererSha256'], manifest['bundleFiles']['render.cjs'], 'renderer'),
        (provenance['source']['lockSha256'], manifest['bundleFiles']['package-lock.json'], 'lock'),
    ]:
        if actual != expected:
            raise ValueError('Replay provenance SHA-256 mismatch: ' + label)
    result = {'result': 'PASS', 'viewId': view['id'], 'sourceCif': view['sourceCif'],
              'sourceSha256': digest(source), 'sceneSha256': digest(scene), 'dimensions': dimensions,
              'png': png.name, 'pngSha256': digest(png),
              'originalRawPngSha256': view['originalRawPngSha256'],
              'pngMatchesOriginal': digest(png) == view['originalRawPngSha256'],
              'state': state.name, 'stateSha256': digest(state),
              'provenance': provenance_path.name, 'containerImageId': provenance['container']['imageId'],
              'packages': provenance['packages'], 'node': provenance['node'],
              'limits': provenance['container']['limits']}
    (output / 'replay-checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
