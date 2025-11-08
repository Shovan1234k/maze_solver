# Docker Setup Guide for Maze Solver

This guide will help you build and push the Maze Solver application to Docker Hub.

## Prerequisites

1. **Docker Desktop** must be installed and running
   - Download from: https://www.docker.com/products/docker-desktop
   - Make sure Docker Desktop is running before proceeding

2. **Docker Hub Account** (for pushing the image)
   - Sign up at: https://hub.docker.com/

## Step 1: Build the Docker Image

**IMPORTANT:** When pushing to Docker Hub, you MUST use the format `username/repository:tag`. 
Using just `maze-solver:latest` will fail because Docker tries to push to the official `library` namespace.

### Option A: Quick Script (Recommended)

**Windows (PowerShell):**
```powershell
.\docker-push.ps1 your-dockerhub-username
```

**Linux/Mac:**
```bash
chmod +x docker-push.sh
./docker-push.sh your-dockerhub-username
```

### Option B: Manual Steps

Open a terminal in the project root directory and run:

```bash
docker build -t your-dockerhub-username/maze-solver:latest .
```

**Note:** Replace `your-dockerhub-username` with your actual Docker Hub username. This format is REQUIRED for pushing to Docker Hub.

## Step 2: Test the Container Locally

Before pushing, test the container locally:

```bash
docker run -d -p 5000:5000 --name maze-solver your-dockerhub-username/maze-solver:latest
```

**Note:** Use the full image name with your username.

Test the API:
```bash
curl http://localhost:5000/api/health
```

You should see: `{"status":"ok"}`

Stop and remove the test container:
```bash
docker stop maze-solver
docker rm maze-solver
```

## Step 3: Tag the Image for Docker Hub

**If you built with the correct name format** (username/repository), you can skip this step.

**If you built with just `maze-solver:latest`**, you need to tag it:

```bash
docker tag maze-solver:latest your-dockerhub-username/maze-solver:latest
```

You can also add version tags:
```bash
docker tag your-dockerhub-username/maze-solver:latest your-dockerhub-username/maze-solver:v1.0.0
```

## Step 4: Login to Docker Hub

```bash
docker login
```

Enter your Docker Hub username and password when prompted.

## Step 5: Push to Docker Hub

Push the image:

```bash
docker push your-dockerhub-username/maze-solver:latest
```

Push version tags if you created them:
```bash
docker push your-dockerhub-username/maze-solver:v1.0.0
```

## Step 6: Verify on Docker Hub

1. Go to https://hub.docker.com/
2. Log in to your account
3. Navigate to your repositories
4. You should see `maze-solver` listed

## Running the Container

### Pull and Run from Docker Hub

Once pushed, anyone can run your container:

```bash
docker pull your-dockerhub-username/maze-solver:latest
docker run -d -p 5000:5000 --name maze-solver your-dockerhub-username/maze-solver:latest
```

### Access the Application

- API Health Check: http://localhost:5000/api/health
- API Endpoints:
  - POST http://localhost:5000/api/solve
  - POST http://localhost:5000/api/compare
  - POST http://localhost:5000/api/generate

## Docker Commands Reference

```bash
# Build image
docker build -t maze-solver:latest .

# Run container
docker run -d -p 5000:5000 --name maze-solver maze-solver:latest

# View running containers
docker ps

# View logs
docker logs maze-solver

# Stop container
docker stop maze-solver

# Remove container
docker rm maze-solver

# Remove image
docker rmi maze-solver:latest

# List images
docker images
```

## Troubleshooting

### Docker Desktop not running
- Make sure Docker Desktop is started
- Check the system tray for Docker icon

### Build fails
- Ensure all files (app.py, maze_solver.py, requirements.txt) are in the project root
- Check Dockerfile syntax
- Make sure you're in the correct directory

### Push fails with "denied: requested access to the resource is denied"
**This is the most common issue!** The problem is the image name format.

**Wrong:**
```bash
docker build -t maze-solver:latest .  # ❌ This won't work for pushing
docker push maze-solver:latest         # ❌ Fails!
```

**Correct:**
```bash
docker build -t your-username/maze-solver:latest .  # ✅ Correct format
docker push your-username/maze-solver:latest         # ✅ Works!
```

**Solution:**
1. Rebuild with the correct format: `docker build -t your-username/maze-solver:latest .`
2. Or tag existing image: `docker tag maze-solver:latest your-username/maze-solver:latest`
3. Then push: `docker push your-username/maze-solver:latest`

### Push fails with "unauthorized: authentication required"
- Run `docker login` and enter your Docker Hub credentials
- Verify your username is correct in the image tag

### Push fails with "repository does not exist"
- Go to https://hub.docker.com/
- Create a new repository named `maze-solver` (or use a different name)
- Make sure the repository name in your tag matches

### Port already in use
- Change the port mapping: `docker run -d -p 8080:5000 ...`
- Or stop the service using port 5000

## Image Details

- **Base Image**: python:3.11-slim
- **Port**: 5000
- **Health Check**: /api/health endpoint
- **Working Directory**: /app

