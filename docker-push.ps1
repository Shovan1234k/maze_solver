# Docker Push Script for Maze Solver
# This script helps you build and push the image to Docker Hub

param(
    [Parameter(Mandatory=$true)]
    [string]$DockerHubUsername,
    
    [Parameter(Mandatory=$false)]
    [string]$ImageTag = "latest",
    
    [Parameter(Mandatory=$false)]
    [string]$RepositoryName = "maze-solver"
)

$ImageName = "$DockerHubUsername/$RepositoryName"
$FullImageName = "$ImageName:$ImageTag"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Maze Solver Docker Build & Push Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Build the image
Write-Host "Step 1: Building Docker image..." -ForegroundColor Yellow
Write-Host "Image will be tagged as: $FullImageName" -ForegroundColor Gray
Write-Host ""

docker build -t $FullImageName .

if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Docker build failed!" -ForegroundColor Red
    exit 1
}

Write-Host "✓ Build successful!" -ForegroundColor Green
Write-Host ""

# Step 2: Also tag as latest if different tag was used
if ($ImageTag -ne "latest") {
    Write-Host "Step 2: Tagging as latest..." -ForegroundColor Yellow
    docker tag $FullImageName "$ImageName:latest"
    Write-Host "✓ Tagged as latest" -ForegroundColor Green
    Write-Host ""
}

# Step 3: Check if logged in
Write-Host "Step 3: Checking Docker Hub login..." -ForegroundColor Yellow
$loginCheck = docker info 2>&1 | Select-String -Pattern "Username"
if (-not $loginCheck) {
    Write-Host "WARNING: You may not be logged in to Docker Hub." -ForegroundColor Yellow
    Write-Host "Please run: docker login" -ForegroundColor Yellow
    Write-Host ""
    $continue = Read-Host "Continue anyway? (y/n)"
    if ($continue -ne "y") {
        Write-Host "Aborted." -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "✓ Docker Hub login detected" -ForegroundColor Green
    Write-Host ""
}

# Step 4: Push the image
Write-Host "Step 4: Pushing image to Docker Hub..." -ForegroundColor Yellow
Write-Host "Pushing: $FullImageName" -ForegroundColor Gray
Write-Host ""

docker push $FullImageName

if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Docker push failed!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Common issues:" -ForegroundColor Yellow
    Write-Host "1. Not logged in: Run 'docker login'" -ForegroundColor Gray
    Write-Host "2. Wrong username: Make sure '$DockerHubUsername' is correct" -ForegroundColor Gray
    Write-Host "3. Repository doesn't exist: Create it at https://hub.docker.com/" -ForegroundColor Gray
    exit 1
}

Write-Host ""
Write-Host "✓ Push successful!" -ForegroundColor Green
Write-Host ""

# Step 5: Push latest tag if different tag was used
if ($ImageTag -ne "latest") {
    Write-Host "Step 5: Pushing latest tag..." -ForegroundColor Yellow
    docker push "$ImageName:latest"
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Latest tag pushed successfully!" -ForegroundColor Green
    }
    Write-Host ""
}

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "SUCCESS!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Your image is now available at:" -ForegroundColor Green
Write-Host "  https://hub.docker.com/r/$ImageName" -ForegroundColor Cyan
Write-Host ""
Write-Host "To pull and run:" -ForegroundColor Yellow
Write-Host "  docker pull $FullImageName" -ForegroundColor Gray
Write-Host "  docker run -d -p 5000:5000 --name maze-solver $FullImageName" -ForegroundColor Gray
Write-Host ""

