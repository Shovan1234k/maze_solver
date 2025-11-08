# Quick Start - Push to Docker Hub

## The Problem
When you try to push an image named `maze-solver:latest`, Docker tries to push to `docker.io/library/maze-solver:latest`, which requires special permissions and will fail.

## The Solution
Always use the format: `your-username/repository-name:tag`

## Quick Commands

### 1. Build with correct format (replace `your-username`):
```bash
docker build -t your-username/maze-solver:latest .
```

### 2. Login to Docker Hub:
```bash
docker login
```

### 3. Push to Docker Hub:
```bash
docker push your-username/maze-solver:latest
```

## Or Use the Helper Script

**Windows:**
```powershell
.\docker-push.ps1 your-username
```

**Linux/Mac:**
```bash
chmod +x docker-push.sh
./docker-push.sh your-username
```

## If You Already Built with Wrong Name

If you already built as `maze-solver:latest`, just tag it:

```bash
docker tag maze-solver:latest your-username/maze-solver:latest
docker push your-username/maze-solver:latest
```

That's it! 🚀

