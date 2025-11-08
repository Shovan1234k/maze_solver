#!/bin/bash
# Docker Push Script for Maze Solver
# This script helps you build and push the image to Docker Hub

# Check if username is provided
if [ -z "$1" ]; then
    echo "Usage: ./docker-push.sh <dockerhub-username> [tag] [repository-name]"
    echo "Example: ./docker-push.sh myusername latest maze-solver"
    exit 1
fi

DOCKERHUB_USERNAME=$1
IMAGE_TAG=${2:-latest}
REPO_NAME=${3:-maze-solver}

IMAGE_NAME="$DOCKERHUB_USERNAME/$REPO_NAME"
FULL_IMAGE_NAME="$IMAGE_NAME:$IMAGE_TAG"

echo "========================================"
echo "Maze Solver Docker Build & Push Script"
echo "========================================"
echo ""

# Step 1: Build the image
echo "Step 1: Building Docker image..."
echo "Image will be tagged as: $FULL_IMAGE_NAME"
echo ""

docker build -t $FULL_IMAGE_NAME .

if [ $? -ne 0 ]; then
    echo "ERROR: Docker build failed!"
    exit 1
fi

echo "✓ Build successful!"
echo ""

# Step 2: Also tag as latest if different tag was used
if [ "$IMAGE_TAG" != "latest" ]; then
    echo "Step 2: Tagging as latest..."
    docker tag $FULL_IMAGE_NAME "$IMAGE_NAME:latest"
    echo "✓ Tagged as latest"
    echo ""
fi

# Step 3: Check if logged in
echo "Step 3: Checking Docker Hub login..."
if ! docker info | grep -q "Username"; then
    echo "WARNING: You may not be logged in to Docker Hub."
    echo "Please run: docker login"
    echo ""
    read -p "Continue anyway? (y/n) " continue
    if [ "$continue" != "y" ]; then
        echo "Aborted."
        exit 1
    fi
else
    echo "✓ Docker Hub login detected"
    echo ""
fi

# Step 4: Push the image
echo "Step 4: Pushing image to Docker Hub..."
echo "Pushing: $FULL_IMAGE_NAME"
echo ""

docker push $FULL_IMAGE_NAME

if [ $? -ne 0 ]; then
    echo "ERROR: Docker push failed!"
    echo ""
    echo "Common issues:"
    echo "1. Not logged in: Run 'docker login'"
    echo "2. Wrong username: Make sure '$DOCKERHUB_USERNAME' is correct"
    echo "3. Repository doesn't exist: Create it at https://hub.docker.com/"
    exit 1
fi

echo ""
echo "✓ Push successful!"
echo ""

# Step 5: Push latest tag if different tag was used
if [ "$IMAGE_TAG" != "latest" ]; then
    echo "Step 5: Pushing latest tag..."
    docker push "$IMAGE_NAME:latest"
    if [ $? -eq 0 ]; then
        echo "✓ Latest tag pushed successfully!"
    fi
    echo ""
fi

echo "========================================"
echo "SUCCESS!"
echo "========================================"
echo ""
echo "Your image is now available at:"
echo "  https://hub.docker.com/r/$IMAGE_NAME"
echo ""
echo "To pull and run:"
echo "  docker pull $FULL_IMAGE_NAME"
echo "  docker run -d -p 5000:5000 --name maze-solver $FULL_IMAGE_NAME"
echo ""

