#!/bin/sh
# Public build: ./src/live.sh https://the-domain  ->  dist/ and ah-breakdown-recovery-website.zip
# Same site, minus the placeholder notes, plus canonical links, sitemap and share image.
set -e
cd "$(dirname "$0")/.."
rm -rf dist ah-breakdown-recovery-website.zip; cp -r site dist
LIVE_URL="$1" python3 src/build.py
B=$(printf %s "$1" | sed -E 's#^https?://[^/]+##')  # folder part of the address, if any
sed -i 's#\(href\|src\)="\./#\1="'"$B"'/#g; s#srcset="\./#srcset="'"$B"'/#g; s#, \./assets#, '"$B"'/assets#g' dist/404.html
printf '/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n/assets/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/img/*\n  Cache-Control: public, max-age=604800\n' > dist/_headers
(cd dist && python3 -c "import shutil;shutil.make_archive('../ah-breakdown-recovery-website','zip','.')")
# Hostinger (LiteSpeed/Apache) copy: same files with .htaccess instead of _headers
rm -rf dist-hostinger ah-breakdown-recovery-hostinger.zip; cp -r dist dist-hostinger; rm dist-hostinger/_headers
cat > dist-hostinger/.htaccess <<'H'
ErrorDocument 404 /404.html
Options -Indexes
AddType image/webp .webp
AddType font/woff2 .woff2
<IfModule mod_rewrite.c>
RewriteEngine On
RewriteCond %{HTTP_HOST} ^www\.(.+)$ [NC]
RewriteRule ^ https://%1%{REQUEST_URI} [R=301,L]
</IfModule>
<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType image/webp "access plus 7 days"
ExpiresByType font/woff2 "access plus 1 year"
</IfModule>
<IfModule mod_headers.c>
Header set X-Content-Type-Options "nosniff"
Header set Referrer-Policy "strict-origin-when-cross-origin"
</IfModule>
H
(cd dist-hostinger && python3 -c "import shutil;shutil.make_archive('../ah-breakdown-recovery-hostinger','zip','.')")
