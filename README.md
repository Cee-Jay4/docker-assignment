# Tiny Wins Journal

## Application Description
Tiny Wins Journal is a simple Flask web application that allows users to record and view their daily achievements. Redis stores the entries.

## Docker Hub Repository
https://hub.docker.com/r/ceejay4/tiny-wins-journal

## Technologies Used
- Python
- Flask
- Redis
- Docker
- Docker Compose

## How to Build and Run
1. Clone this repository.
2. Navigate into the project directory.
3. Build the application:

   docker compose build

4. Start the services:

   docker compose up -d

5. Open http://localhost:5000 in your browser.

## Docker Volumes
A named Docker volume called redis_data is mounted to /data inside the Redis container. This allows Redis data to persist even when containers are stopped or recreated.

## Docker Networking
Docker Compose creates a default bridge network for the services. The Flask application communicates with Redis using the service hostname redis.

## Docker Compose Services
- web: Runs the Flask application on port 5000.
- redis: Stores journal entries and uses a named volume for persistent data.

## What I Learned
I learned how to build a Docker image, run multiple containers with Docker Compose, configure container networking, use named volumes for persistent storage, and publish a Docker image to Docker Hub.
