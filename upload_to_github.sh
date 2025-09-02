#!/bin/bash

# Simple GitHub Upload Script
echo "🚀 Email Router Project - GitHub Upload Helper"
echo "=============================================="
echo ""

echo "📝 Instructions:"
echo "1. First, create a new repository on GitHub.com"
echo "2. Copy the repository URL (e.g., https://github.com/username/repo-name.git)"
echo "3. Run this script with your repository URL"
echo ""

if [ $# -eq 0 ]; then
    echo "❌ Please provide your GitHub repository URL"
    echo "Usage: ./upload_to_github.sh https://github.com/username/repo-name.git"
    exit 1
fi

REPO_URL=$1

echo "🔧 Setting up repository..."
echo "Repository URL: $REPO_URL"
echo ""

# Remove current origin if it exists
git remote remove origin 2>/dev/null

# Add new origin
git remote add origin $REPO_URL

# Push to GitHub
echo "🚀 Uploading to GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 Success! Your project is now on GitHub!"
    echo "📋 Repository: $REPO_URL"
else
    echo ""
    echo "❌ Upload failed. Please check:"
    echo "1. Repository URL is correct"
    echo "2. Repository exists on GitHub"
    echo "3. You have write permissions"
fi
