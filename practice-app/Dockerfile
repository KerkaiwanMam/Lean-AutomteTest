# ShopLab container — used in CI and for shared test environments (Module 18).
#   docker build -t shoplab ./practice-app
#   docker run --rm -p 3000:3000 shoplab
#   docker run --rm -p 3000:3000 -e BUG_MODE=1 shoplab        # bug mode
FROM node:24-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --omit=dev
COPY src ./src
COPY public ./public
# Test hooks (/api/test/*) stay enabled on purpose: the course needs reset/bug mode.
# For a production-like image set NODE_ENV=production (hooks are then not mounted, REQ-SEC-05).
ENV PORT=3000 SHOPLAB_DATA_DIR=/app/data
EXPOSE 3000
# start-interval: probe every second while starting, so "healthy" comes after ~1 s instead of the first 10 s tick
HEALTHCHECK --interval=10s --timeout=3s --start-period=20s --start-interval=1s CMD wget -qO- http://localhost:3000/api/health || exit 1
CMD ["node", "--no-warnings=ExperimentalWarning", "src/server.js"]
