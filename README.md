# Irrigation Automation Application - Docker

Docker application for running Irrigation automation predictions.

## Prerequisites

- Docker installed on your system

## Building the Docker Image
```bash
docker build -t irrigation-app .
```

## Running the Container
```bash
docker run --rm irrigation-app
```

## Model Package

This application uses the Irrigaion predictions model package from:
https://github.com/PagnaMMA/irrigation-automation-model-package (main branch)

## Pushing to Docker Hub
```bash
# Login to Docker Hub
docker login

# Tag the image
docker tag irrigation-app PagnaMMA/irrigation-app:latest

# Push to Docker Hub
docker push PagnaMMA/irrigation-app:latest
```
```