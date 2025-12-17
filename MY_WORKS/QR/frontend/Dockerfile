FROM nginx:1.25-alpine


# Copy site files
COPY site /usr/share/nginx/html
# Copy nginx config
COPY nginx.conf /etc/nginx/conf.d/default.conf


# Expose HTTP
EXPOSE 80