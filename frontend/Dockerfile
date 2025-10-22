FROM nginx:alpine

# Copy static files
COPY index.html /usr/share/nginx/html/index.html
COPY script.js /usr/share/nginx/html/script.js

# Replace default config with custom reverse proxy
COPY nginx.conf /etc/nginx/nginx.conf

