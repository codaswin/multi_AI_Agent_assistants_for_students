# frontend/Dockerfile
FROM node:20-alpine

WORKDIR /app

# We will mount the local directory via docker-compose, 
# but setting this up prepares us for production builds later.
COPY package*.json ./
RUN npm install

# Expose Vite's default port
EXPOSE 5173

# Run Vite, allowing host connections so your browser can access it
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]