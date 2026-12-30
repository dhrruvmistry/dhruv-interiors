#!/bin/sh
# Builds the site and publishes only the finished files.
# Never deploy from this folder itself: it holds original client photos.
set -e
cd "$(dirname "$0")"
npx vite build
mkdir -p .deploy
rsync -a --delete --exclude .vercel --exclude .gitignore --exclude .DS_Store dist/ .deploy/
cp vercel.json .deploy/vercel.json
npx vercel link --cwd .deploy --project dhruv-interiors --yes
npx vercel deploy --cwd .deploy --prod --yes
