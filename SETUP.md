# Setup Guide - Mumbai Street Food Guide

## Quick Start

### 1. Prerequisites Check

Ensure you have:
- Python 3.10 or higher
- pip package manager
- AWS account with credentials configured

### 2. Clone and Navigate

```bash
git clone <your-repository-url>
cd kiro-local-guide
```

### 3. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure AWS Credentials

The application uses Strands Agents which requires AWS credentials:

```bash
aws configure
```

Enter your:
- AWS Access Key ID
- AWS Secret Access Key
- Default region (e.g., us-east-1)
- Default output format (json)

Alternatively, set environment variables:
```bash
export AWS_ACCESS_KEY_ID=your_key
export AWS_SECRET_ACCESS_KEY=your_secret
export AWS_DEFAULT_REGION=us-east-1
```

### 6. Verify .kiro Directory

Ensure the `.kiro` directory exists with `product.md`:
```bash
ls .kiro/product.md
```

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## Troubleshooting

### Issue: "product.md not found"
**Solution**: Ensure `.kiro/product.md` exists in the project root

### Issue: AWS Credentials Error
**Solution**: Configure AWS credentials using `aws configure` or environment variables

### Issue: Module Not Found
**Solution**: 
```bash
pip install -r requirements.txt
```

### Issue: Port Already in Use
**Solution**: 
```bash
streamlit run app.py --server.port 8502
```

## Testing the Application

Once running, try these example questions:

1. "What's the best street food for breakfast in Mumbai?"
2. "Tell me about Vada Pav"
3. "I have ₹100, what can I eat?"
4. "What does 'pav' mean?"
5. "I'm vegetarian, what are my options?"

## Next Steps

- Read the README.md for detailed documentation
- Check BLOG_POST.md for technical details
- Customize product.md to add more local knowledge
- Extend the application with new features