# AWS Configuration

This directory contains AWS configuration files for the Mumbai Street Food Guide application.

## Files

- `config.json` - Main configuration file with AWS and Bedrock settings
- `credentials.example` - Example credentials file (template)

## Setup Instructions

### Option 1: Using config.json

1. Edit `config.json` and fill in your AWS credentials:
```json
{
  "aws": {
    "access_key_id": "YOUR_ACTUAL_ACCESS_KEY_ID",
    "secret_access_key": "YOUR_ACTUAL_SECRET_ACCESS_KEY",
    "session_token": "YOUR_SESSION_TOKEN_IF_NEEDED",
    "region": "us-west-2"
  },
  "bedrock": {
    "region": "us-west-2",
    "model_id": "us.amazon.nova-lite-v1:0",
    "bearer_token": "YOUR_BEDROCK_BEARER_TOKEN"
  }
}
```

2. The application will load these credentials automatically.

### Option 2: Using Environment Variables (Recommended)

Set the following environment variables:

```bash
# Windows PowerShell
$env:AWS_ACCESS_KEY_ID="your_access_key_id"
$env:AWS_SECRET_ACCESS_KEY="your_secret_access_key"
$env:AWS_SESSION_TOKEN="your_session_token_if_needed"
$env:AWS_DEFAULT_REGION="us-west-2"
$env:BEDROCK_REGION="us-west-2"
$env:BEDROCK_MODEL_ID="us.amazon.nova-lite-v1:0"
$env:AWS_BEARER_TOKEN_BEDROCK="your_bedrock_bearer_token"

# Linux/Mac
export AWS_ACCESS_KEY_ID="your_access_key_id"
export AWS_SECRET_ACCESS_KEY="your_secret_access_key"
export AWS_SESSION_TOKEN="your_session_token_if_needed"
export AWS_DEFAULT_REGION="us-west-2"
export BEDROCK_REGION="us-west-2"
export BEDROCK_MODEL_ID="us.amazon.nova-lite-v1:0"
export AWS_BEARER_TOKEN_BEDROCK="your_bedrock_bearer_token"
```

### Option 3: Using AWS CLI

Configure using AWS CLI (recommended for security):

```bash
aws configure
```

This will create credentials in `~/.aws/credentials` and `~/.aws/config`.

## Required AWS Services

The application uses:
- **AWS Bedrock** - For AI model access (Nova models)
  - Requires Bedrock API bearer token for authentication
  - Set via `AWS_BEARER_TOKEN_BEDROCK` environment variable or in `config.json`
- **AWS S3** (if using memory tools) - For storing conversation context

## Security Notes

⚠️ **Important**: 
- Never commit actual credentials to Git
- The `.aws` directory should be in `.gitignore` (credentials files)
- Use environment variables or AWS CLI for production
- Rotate credentials regularly

## Bedrock Model IDs

Available Nova models:
- `us.amazon.nova-lite-v1:0` - Lite model (faster, lower cost)
- `us.amazon.nova-pro-v1:0` - Pro model (more capable)

## Region Selection

Common regions for Bedrock:
- `us-west-2` (Oregon) - Default
- `us-east-1` (N. Virginia)
- `ap-south-1` (Mumbai) - For India

Make sure Bedrock is available in your selected region.

