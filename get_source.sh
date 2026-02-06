#!/bin/bash
#!/bin/bash
set -e

VER="4.7.4"
PREFIX="./build"

echo "📦 Installing TypeScript v${VER} into ${PREFIX}"
npm install typescript@${VER} --prefix "$PREFIX"