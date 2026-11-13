FROM node:22.16.0-bookworm-slim@sha256:048ed02c5fd52e86fda6fbd2f6a76cf0d4492fd6c6fee9e2c463ed5108da0e34

ENV DEBIAN_FRONTEND=noninteractive \
    LIBGL_ALWAYS_SOFTWARE=1 \
    LP_NUM_THREADS=4 \
    npm_config_jobs=4 \
    NODE_ENV=production
RUN sed -i 's|http://deb.debian.org/debian|http://mirrors.ustc.edu.cn/debian|g' /etc/apt/sources.list.d/debian.sources \
    && apt-get update && apt-get install -y --no-install-recommends \
    build-essential python3 pkg-config ca-certificates \
    libxi-dev libglu1-mesa-dev libglew-dev libgl1-mesa-dri libosmesa6 \
    libcairo2-dev libpango1.0-dev libjpeg-dev libgif-dev librsvg2-dev \
    xvfb xauth fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /opt/renderer
COPY package.json package-lock.json ./
RUN npm ci --omit=dev --no-audit --no-fund \
    && npm ls --all --json > dependency-tree.json \
    && dpkg-query -W -f='${Package}\t${Version}\n' > os-packages.tsv \
    && npm cache clean --force
COPY render.cjs ./
ENTRYPOINT ["xvfb-run", "-a", "-s", "-screen 0 1600x1200x24 -nolisten tcp", "node", "/opt/renderer/render.cjs"]
