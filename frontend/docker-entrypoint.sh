#!/bin/sh
set -e

# Inject runtime environment variable into env-config.js
echo "window.env = { API_URL: \"${API_URL}\" };" > /usr/share/nginx/html/env-config.js
