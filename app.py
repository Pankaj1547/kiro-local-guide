"""
Mumbai Street Food Guide - Local Guide Application
A Streamlit-based application that helps users discover Mumbai's street food culture
using AI powered by Strands Agents with local context from product.md
"""

import streamlit as st
import os
from pathlib import Path
from strands import Agent
from strands_tools import memory
import json

# Try to load AWS config from .aws/config.json
aws_config_path = Path(__file__).parent / ".aws" / "config.json"
if aws_config_path.exists():
    try:
        with open(aws_config_path, 'r') as f:
            aws_config = json.load(f)
            if 'aws' in aws_config:
                aws_settings = aws_config['aws']
                if aws_settings.get('access_key_id') and aws_settings['access_key_id'] != 'YOUR_AWS_ACCESS_KEY_ID':
                    os.environ['AWS_ACCESS_KEY_ID'] = aws_settings['access_key_id']
                if aws_settings.get('secret_access_key') and aws_settings['secret_access_key'] != 'YOUR_AWS_SECRET_ACCESS_KEY':
                    os.environ['AWS_SECRET_ACCESS_KEY'] = aws_settings['secret_access_key']
                if aws_settings.get('region'):
                    os.environ['AWS_DEFAULT_REGION'] = aws_settings['region']
                if aws_settings.get('session_token'):
                    os.environ['AWS_SESSION_TOKEN'] = aws_settings['session_token']
            if 'bedrock' in aws_config:
                bedrock_settings = aws_config['bedrock']
                if bedrock_settings.get('region'):
                    os.environ['BEDROCK_REGION'] = bedrock_settings['region']
                if bedrock_settings.get('model_id'):
                    os.environ['BEDROCK_MODEL_ID'] = bedrock_settings['model_id']
                if bedrock_settings.get('bearer_token'):
                    os.environ['AWS_BEARER_TOKEN_BEDROCK'] = bedrock_settings['bearer_token']
    except Exception as e:
        st.warning(f"Could not load AWS config: {e}. Using environment variables or AWS CLI config.")

# Page configuration
st.set_page_config(
    page_title="Mumbai Street Food Guide",
    page_icon="🍜",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #FF6B35;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #4A4A4A;
        text-align: center;
        margin-bottom: 2rem;
    }
    .food-card {
        background-color: #FFF5F0;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #FF6B35;
        margin: 1rem 0;
    }
    .stButton>button {
        background-color: #FF6B35;
        color: white;
        border-radius: 5px;
        padding: 0.5rem 2rem;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'agent' not in st.session_state:
    # Load local context from product.md
    product_md_path = Path(__file__).parent / ".kiro" / "product.md"
    
    if product_md_path.exists():
        with open(product_md_path, 'r', encoding='utf-8') as f:
            local_context = f.read()
        
        # Initialize agent with memory
        st.session_state.agent = Agent(
            tools=[memory],
            system_prompt=f"""You are a friendly and knowledgeable Mumbai Street Food Guide assistant. 
You have deep knowledge about Mumbai's street food culture, local slang, popular food items, 
best locations, prices, and cultural context.

Use the following local context to help users:
{local_context}

When helping users:
1. Be warm, friendly, and enthusiastic about Mumbai's food culture
2. Use local terms and slang naturally (explain when needed)
3. Provide specific recommendations based on budget, location, and preferences
4. Include price ranges, best times to visit, and cultural context
5. Suggest food combinations and explain what makes each dish special
6. Warn about spice levels when appropriate
7. Share interesting cultural stories about the food when relevant

Always respond in a conversational, helpful manner that makes users excited to try Mumbai's street food!"""
        )
        
        # Store the context in memory for the agent
        st.session_state.agent.tool.memory(
            action="store",
            content=f"Mumbai Street Food Guide Context: {local_context}"
        )
    else:
        st.error("Error: product.md not found in .kiro directory!")
        st.stop()

# Header
st.markdown('<h1 class="main-header">🍜 Mumbai Street Food Guide</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Your AI-powered local guide to Mumbai\'s amazing street food culture</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("📋 Quick Info")
    st.markdown("""
    **Popular Items:**
    - Vada Pav
    - Pav Bhaji
    - Bhel Puri
    - Misal Pav
    - Pani Puri
    
    **Ask me about:**
    - Food recommendations
    - Best locations
    - Price ranges
    - Local slang
    - Cultural context
    - Dietary options
    """)
    
    st.header("💡 Example Questions")
    example_questions = [
        "What's the best street food for breakfast in Mumbai?",
        "Tell me about Vada Pav and where to find the best one",
        "I have ₹100, what can I eat?",
        "What does 'pav' mean?",
        "I'm vegetarian, what are my options?",
        "What's the difference between Bhel Puri and Sev Puri?",
        "Where should I go for street food near Juhu?",
        "What's a good food combination to try?",
    ]
    
    for q in example_questions:
        if st.button(q, key=f"example_{hash(q)}", use_container_width=True):
            st.session_state.user_input = q

# Main content area
st.markdown("### 💬 Ask me anything about Mumbai's street food!")

# Chat interface
if 'messages' not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Namaste! 👋 I'm your Mumbai Street Food Guide. I can help you discover amazing street food, understand local culture, find the best places, and learn about prices and local slang. What would you like to know?"
        }
    ]

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Ask about Mumbai street food...")

# Handle example question clicks
if 'user_input' in st.session_state:
    user_input = st.session_state.user_input
    del st.session_state.user_input

if user_input:
    # Add user message to chat
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking about Mumbai's amazing street food..."):
            try:
                # Query the agent
                response = st.session_state.agent(user_input)
                
                # Extract the response text
                if hasattr(response, 'content'):
                    response_text = response.content
                elif isinstance(response, str):
                    response_text = response
                else:
                    response_text = str(response)
                
                st.markdown(response_text)
                st.session_state.messages.append({"role": "assistant", "content": response_text})
                
            except Exception as e:
                error_msg = f"Sorry, I encountered an error: {str(e)}. Please try again!"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem;'>
    <p>🍜 Powered by Strands Agents with local Mumbai context</p>
    <p>Built for AI for Bharat Workshop 5 - The Local Guide</p>
</div>
""", unsafe_allow_html=True)
