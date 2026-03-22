FROM node:16

WORKDIR /app

COPY ./app/package.json .
COPY ./app/package-lock.json .

RUN npm ci --only=production

COPY ./app .

ENTRYPOINT node app.js
