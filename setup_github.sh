#!/bin/bash

# Email Router Agentic Workflow - GitHub Setup Script
# This script helps you set up your GitHub repository

echo "🚀 Email Router Agentic Workflow - GitHub Setup"
echo "=============================================="
echo ""

# Check if we're in a git repository (look in parent directory too)
if [ ! -d ".git" ] && [ ! -d "../.git" ]; then
    echo "❌ Error: Not in a git repository. Please run this script from the project directory."
    exit 1
fi

# If we're in a subdirectory, change to the git root
if [ -d "../.git" ]; then
    echo "📁 Changing to git repository root..."
    cd ..
fi

echo "✅ Git repository detected"
echo ""

# Show current remote
echo "📡 Current remote origin:"
git remote -v
echo ""

# Get user input for new repository
echo "📝 Please provide your GitHub repository details:"
echo ""
read -p "Enter your GitHub username: " GITHUB_USERNAME
read -p "Enter your repository name (default: email-router-agentic-workflow): " REPO_NAME

# Set default repository name if empty
if [ -z "$REPO_NAME" ]; then
    REPO_NAME="email-router-agentic-workflow"
fi

echo ""
echo "🔧 Setting up GitHub repository..."
echo "Repository URL: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
echo ""

# Remove current origin
echo "🗑️  Removing current origin..."
git remote remove origin

# Add new origin
echo "➕ Adding new origin..."
git remote add origin "https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"

# Show new remote
echo ""
echo "📡 New remote origin:"
git remote -v
echo ""

# Check if repository exists
echo "🔍 Checking if repository exists..."
if git ls-remote origin &> /dev/null; then
    echo "✅ Repository exists and is accessible"
    echo ""
    echo "🚀 Pushing code to GitHub..."
    git push -u origin main
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "🎉 Success! Your project has been pushed to GitHub!"
        echo "📋 Repository URL: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
        echo ""
        echo "📝 Next steps:"
        echo "1. Visit your repository on GitHub"
        echo "2. Add a description and topics"
        echo "3. Share your project with others!"
    else
        echo "❌ Error: Failed to push to GitHub. Please check your repository URL and permissions."
    fi
else
    echo "❌ Repository not found or not accessible."
    echo ""
    echo "📝 Please create the repository first:"
    echo "1. Go to https://github.com/new"
    echo "2. Repository name: $REPO_NAME"
    echo "3. Description: AI-powered agentic workflow for Email Router project management"
    echo "4. Choose Public or Private"
    echo "5. Don't initialize with README"
    echo "6. Click 'Create repository'"
    echo ""
    echo "Then run this script again."
fi

echo ""
echo "✨ Setup complete!"
