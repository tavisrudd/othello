#!/usr/bin/env bash
# Prepare browser dependencies in a private preview directory.
set -eu
mkdir -p "${1:?supply a preview directory}/assets"
cd "$1/assets"
curl -fsSL 'https://fonts.googleapis.com/css2?family=IBM+Plex+Mono&family=STIX+Two+Text:ital,wght@0,400;0,600;1,400&display=swap' > webfonts.css
sed -n 's/.*url(\([^)]*\)).*/\1/p' webfonts.css | while read -r url; do
  curl -fsSL "$url" -o "./${url##*/}"
done
sed -E 's@https://[^)]+/@@g' webfonts.css > fonts.css
for family in ibmplexmono stixtwotext; do
  curl -fsSL "https://raw.githubusercontent.com/google/fonts/main/ofl/$family/OFL.txt" -o "$family-LICENSE.txt"
done
curl -fsSL https://registry.npmjs.org/katex/-/katex-0.16.22.tgz -o katex.tgz
echo 'e9e0d167db3175481cbadaff38e8d90b130f6a3ddb451a47e43c577fd511f365  katex.tgz' | sha256sum -c -
tar -xzf katex.tgz package/dist/katex.min.js package/dist/katex.min.css package/dist/contrib/auto-render.min.js package/dist/fonts package/LICENSE
rm katex.tgz webfonts.css
