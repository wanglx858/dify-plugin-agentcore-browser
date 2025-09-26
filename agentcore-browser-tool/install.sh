#!/bin/bash

echo "Installing AWS AgentCore Browser Tool dependencies..."

# Install Python dependencies
pip install -r requirements.txt

# Check if AWS CLI is installed
if command -v aws &> /dev/null; then
    echo "✅ AWS CLI is installed"
    
    # Check if AWS credentials are configured
    if aws sts get-caller-identity &> /dev/null; then
        echo "✅ AWS credentials are configured"
    else
        echo "⚠️  AWS credentials not configured. Please run 'aws configure'"
    fi
else
    echo "⚠️  AWS CLI not found. Please install AWS CLI:"
    echo "macOS: brew install awscli"
    echo "Ubuntu/Debian: sudo apt-get install awscli"
    echo "Or visit: https://aws.amazon.com/cli/"
fi

echo ""
echo "Installation completed!"
echo ""
echo "Setup checklist:"
echo "1. ✅ Install dependencies (completed)"
echo "2. Configure AWS credentials: aws configure"
echo "3. Copy .env.example to .env and configure your Dify debug settings"
echo "4. Run: python -m main"
echo ""
echo "To test the plugin:"
echo "python test_tool.py"
echo ""
echo "Required AWS permissions:"
echo "- bedrock:InvokeModel"
echo "- bedrock-agentcore:*"