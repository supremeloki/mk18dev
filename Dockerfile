# Preview the portfolio exactly as it is served in production.
FROM nginx:alpine

COPY . /usr/share/nginx/html
RUN rm -rf /usr/share/nginx/html/.git /usr/share/nginx/html/tests /usr/share/nginx/html/tools

EXPOSE 80
