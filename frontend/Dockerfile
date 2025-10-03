FROM node:20-alpine
WORKDIR /app

# copia package.json e, se existir, o package-lock.json
COPY package*.json ./

# usa npm ci se houver lockfile; senão, npm install
RUN if [ -f package-lock.json ]; then npm ci; else npm install; fi

# copia o restante do código
COPY . .

RUN npm run build
EXPOSE 3000
CMD ["npm", "start"]

