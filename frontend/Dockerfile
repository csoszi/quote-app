FROM nginx:alpine

# Copy static files
COPY ./dist /usr/share/nginx/html

# Add startup script for dynamic env injection
COPY docker-entrypoint.sh /docker-entrypoint.d/00-env.sh
RUN chmod +x /docker-entrypoint.d/00-env.sh
