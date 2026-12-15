# MAX HRMS documentation site — VitePress static build served by nginx.
# Built automatically as part of the `docs` compose service.

FROM node:20-alpine AS build
# git needed by VitePress lastUpdated/git-based features
RUN apk add --no-cache git
WORKDIR /app

COPY package.json package-lock.json ./
RUN npm ci --no-audit --no-fund

COPY docs ./docs
RUN npm run docs:build

FROM nginx:alpine
COPY docs/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/docs/.vitepress/dist /usr/share/nginx/html
EXPOSE 80
