"""
Helper script to load AWS configuration from .aws/config.json
This can be used to set environment variables from the config file.
"""

import json
import os
from pathlib import Path

def load_aws_config():
    """Load AWS configuration from .aws/config.json and set environment variables."""
    config_path = Path(__file__).parent / "config.json"
    
    if not config_path.exists():
        print(f"Warning: {config_path} not found. Using environment variables or AWS CLI config.")
        return False
    
    try:
        with open(config_path, 'r') as f:
            config = json.load(f)
        
        # Set AWS credentials
        if 'aws' in config:
            aws_config = config['aws']
            if 'access_key_id' in aws_config and aws_config['access_key_id'] != 'YOUR_AWS_ACCESS_KEY_ID':
                os.environ['AWS_ACCESS_KEY_ID'] = aws_config['access_key_id']
            if 'secret_access_key' in aws_config and aws_config['secret_access_key'] != 'YOUR_AWS_SECRET_ACCESS_KEY':
                os.environ['AWS_SECRET_ACCESS_KEY'] = aws_config['secret_access_key']
            if 'region' in aws_config:
                os.environ['AWS_DEFAULT_REGION'] = aws_config['region']
            if 'session_token' in aws_config and aws_config['session_token']:
                os.environ['AWS_SESSION_TOKEN'] = aws_config['session_token']
        
        # Set Bedrock configuration
        if 'bedrock' in config:
            bedrock_config = config['bedrock']
            if 'region' in bedrock_config:
                os.environ['BEDROCK_REGION'] = bedrock_config['region']
            if 'model_id' in bedrock_config:
                os.environ['BEDROCK_MODEL_ID'] = bedrock_config['model_id']
            if 'bearer_token' in bedrock_config:
                os.environ['AWS_BEARER_TOKEN_BEDROCK'] = bedrock_config['bearer_token']
        
        # Set AWS session token if present
        if 'aws' in config:
            aws_config = config['aws']
            if 'session_token' in aws_config and aws_config['session_token']:
                os.environ['AWS_SESSION_TOKEN'] = aws_config['session_token']
        
        print("AWS configuration loaded successfully from .aws/config.json")
        return True
        
    except json.JSONDecodeError as e:
        print(f"Error parsing config.json: {e}")
        return False
    except Exception as e:
        print(f"Error loading config: {e}")
        return False

if __name__ == "__main__":
    load_aws_config()

