# Building a Local Guide: Mumbai Street Food AI Assistant

## Introduction

In this blog post, I'll walk you through building "The Local Guide" - an AI-powered application that understands Mumbai's street food culture. This project demonstrates how to leverage custom context files with AI agents to create culturally-aware applications that can help users navigate local nuances.

## The Problem

When visiting or living in Mumbai, discovering authentic street food can be overwhelming. With hundreds of food items, local slang, varying prices, and cultural context, newcomers need a guide that:
- Understands local food culture and terminology
- Provides personalized recommendations based on budget and preferences
- Explains cultural significance and etiquette
- Suggests locations and timing

Traditional apps lack the cultural understanding needed to provide truly helpful local guidance.

## The Solution

I built a Streamlit-based web application powered by Strands Agents that uses a custom context file (`.kiro/product.md`) to teach the AI about Mumbai's street food culture. The application provides:

1. **Intelligent Food Recommendations**: Based on budget, location, dietary preferences
2. **Local Slang Translation**: Explains Mumbai-specific terms naturally
3. **Cultural Context**: Shares stories and significance of food items
4. **Location Intelligence**: Suggests best areas based on user queries
5. **Price Guidance**: Provides current price ranges for planning

## Architecture Overview

```
┌─────────────────┐
│  Streamlit UI   │
│  (User Chat)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Strands Agent   │
│  (AI Engine)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Memory Tools   │
│  (Context)      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ product.md      │
│ (Local Context) │
└─────────────────┘
```

## Implementation Details

### 1. Custom Context File (`.kiro/product.md`)

The heart of the application is the `product.md` file that contains comprehensive knowledge about Mumbai's street food:

```markdown
# Mumbai Street Food Guide - Local Context

## Popular Street Food Items
1. **Vada Pav** - Mumbai's signature street food...
2. **Pav Bhaji** - A spicy vegetable curry...
...

## Local Slang and Terms
- **Pav** - Bread roll (Portuguese origin)
- **Bhaji** - Vegetable curry
...

## Popular Food Areas
1. **Juhu Beach** - Famous for Pav Bhaji...
...
```

This file includes:
- Detailed descriptions of 8+ popular food items
- Local slang dictionary with explanations
- Popular food areas with context
- Price ranges and timing information
- Dietary considerations
- Cultural etiquette and tips

### 2. Streamlit Application

The main application (`app.py`) creates an interactive chat interface:

```python
# Load local context
product_md_path = Path(__file__).parent / ".kiro" / "product.md"
with open(product_md_path, 'r', encoding='utf-8') as f:
    local_context = f.read()

# Initialize agent with context
agent = Agent(
    tools=[memory],
    system_message=f"""You are a friendly Mumbai Street Food Guide...
    {local_context}
    ..."""
)

# Store context in memory
agent.tool.memory(
    action="store",
    content=f"Mumbai Street Food Guide Context: {local_context}"
)
```

Key features:
- Chat-based interface for natural conversations
- Example questions for quick start
- Beautiful UI with custom CSS
- Error handling and loading states

### 3. AI Agent Configuration

The Strands Agent is configured with:
- **Memory Tools**: For storing and retrieving local context
- **Custom System Message**: Injects Mumbai food culture knowledge
- **Conversational Tone**: Optimized for friendly, helpful responses

## How Kiro Accelerated Development

Kiro (the AI coding assistant) was instrumental in building this application:

### 1. Context Structuring
**Challenge**: Organizing comprehensive Mumbai food knowledge into a structured format.

**Kiro's Help**: 
- Suggested logical sections (food items, slang, locations, etc.)
- Helped format the content for easy AI consumption
- Ensured cultural nuances were captured accurately

**Code Snippet**:
```python
# Kiro helped structure the product.md with clear sections:
# - Popular Street Food Items (with descriptions, prices, cultural significance)
# - Local Slang and Terms (with explanations)
# - Popular Food Areas (with context)
# - Food Timing and Culture
# - Dietary Considerations
```

### 2. Application Architecture
**Challenge**: Building a user-friendly interface that integrates with Strands Agents.

**Kiro's Help**:
- Generated complete Streamlit application structure
- Created chat interface with message history
- Added sidebar with example questions
- Implemented proper session state management

**Code Snippet**:
```python
# Kiro generated the complete Streamlit app structure:
if 'agent' not in st.session_state:
    # Load context and initialize agent
    product_md_path = Path(__file__).parent / ".kiro" / "product.md"
    # ... initialization code
```

### 3. AI Integration
**Challenge**: Integrating custom context with Strands Agents effectively.

**Kiro's Help**:
- Showed how to load and inject context into system messages
- Demonstrated memory tool usage for context storage
- Optimized prompt engineering for food recommendations

**Code Snippet**:
```python
# Kiro helped configure the agent with local context:
agent = Agent(
    tools=[memory],
    system_message=f"""You are a friendly Mumbai Street Food Guide...
    Use the following local context: {local_context}
    When helping users:
    1. Be warm and enthusiastic
    2. Use local terms naturally
    3. Provide specific recommendations
    ..."""
)
```

### 4. Error Handling
**Challenge**: Ensuring robust error handling for production use.

**Kiro's Help**:
- Added try-catch blocks for agent queries
- Implemented graceful error messages
- Added loading states for better UX

**Code Snippet**:
```python
# Kiro suggested error handling:
try:
    response = st.session_state.agent(user_input)
    # Process response
except Exception as e:
    error_msg = f"Sorry, I encountered an error: {str(e)}"
    st.error(error_msg)
```

### 5. Documentation
**Challenge**: Creating comprehensive documentation.

**Kiro's Help**:
- Generated README with installation instructions
- Created usage examples
- Documented architecture and technical details

## Key Code Snippets

### Loading Custom Context

```python
# Load local context from .kiro/product.md
product_md_path = Path(__file__).parent / ".kiro" / "product.md"

if product_md_path.exists():
    with open(product_md_path, 'r', encoding='utf-8') as f:
        local_context = f.read()
    
    # Initialize agent with context
    agent = Agent(
        tools=[memory],
        system_message=f"""You are a Mumbai Street Food Guide...
        {local_context}
        ..."""
    )
```

### Querying the Agent

```python
# User asks a question
user_input = "What's the best street food for breakfast?"

# Get AI response
with st.spinner("Thinking about Mumbai's amazing street food..."):
    response = agent(user_input)
    st.markdown(response.content)
```

### Memory Integration

```python
# Store context in memory for retrieval
agent.tool.memory(
    action="store",
    content=f"Mumbai Street Food Guide Context: {local_context}"
)

# Agent can now retrieve this context during conversations
```

## Results and Screenshots

### Application Interface

[Include screenshot of the Streamlit app showing:]
- Main chat interface
- Example questions in sidebar
- Sample conversation about Vada Pav
- Response showing local context and recommendations

### Example Conversations

**User**: "What's the best street food for breakfast in Mumbai?"

**AI Response**: 
"Great question! For breakfast in Mumbai, I'd highly recommend:

1. **Vada Pav** (₹10-25) - Mumbai's signature street food! A spicy potato fritter in a bread bun, often called the 'poor man's burger'. Best enjoyed with green chutney and a cutting chai. Popular spots: Ashok Vada Pav near CST, Anand Vada Pav in Dadar.

2. **Misal Pav** (₹60-120) - A spicy curry made with sprouted lentils, served with pav, farsan (crispy toppings), and lemon. Perfect for a hearty breakfast. Try Aaswad in Dadar or Prakash in Shivaji Park.

3. **Poha** - Flattened rice cooked with onions, spices, and peanuts. Light and delicious!

The best time for breakfast street food is 7-10 AM. Most vendors are busiest during this time, ensuring fresh food!"

**User**: "I have ₹100, what can I eat?"

**AI Response**:
"With ₹100, you have great options! Here's what I'd suggest:

**Option 1: Variety Combo** (Perfect for trying multiple items)
- Vada Pav (₹15) + Cutting Chai (₹10) = ₹25
- Bhel Puri (₹40) = ₹40
- Pani Puri (₹30) = ₹30
- **Total: ₹95** - You'll have ₹5 left!

**Option 2: Hearty Meal**
- Pav Bhaji (₹80) with extra butter
- Cutting Chai (₹10)
- **Total: ₹90**

**Option 3: Classic Mumbai Experience**
- Misal Pav (₹70)
- Vada Pav (₹15)
- **Total: ₹85**

All these are vegetarian options. If you want non-veg, you could get a Kathi Roll (₹80-100) or Frankie (₹60-80). Where in Mumbai are you? I can suggest specific locations!"

## Technical Challenges and Solutions

### Challenge 1: Context Size
**Problem**: Large context file might exceed token limits.

**Solution**: 
- Structured context efficiently
- Used memory tools for storage
- Agent retrieves relevant parts as needed

### Challenge 2: Maintaining Cultural Accuracy
**Problem**: Ensuring AI responses reflect authentic Mumbai culture.

**Solution**:
- Comprehensive `product.md` with verified information
- System message emphasizes cultural authenticity
- Example responses guide the AI's tone

### Challenge 3: User Experience
**Problem**: Making the interface intuitive and engaging.

**Solution**:
- Chat-based interface for natural conversations
- Example questions for quick start
- Beautiful UI with custom styling
- Loading states and error handling

## Future Enhancements

1. **Multi-city Support**: Extend to other Indian cities
2. **Image Integration**: Add food photos for visual reference
3. **Maps Integration**: Show exact locations on maps
4. **User Reviews**: Allow users to share experiences
5. **Voice Interface**: Add voice input/output
6. **Multi-language**: Support Hindi, Marathi, and other languages

## Conclusion

This project demonstrates how custom context files can empower AI applications to understand and communicate local culture effectively. By combining Strands Agents with comprehensive local knowledge, we created an application that truly understands Mumbai's street food scene.

The `.kiro/product.md` approach makes it easy to:
- Update knowledge without code changes
- Extend to other cities/cultures
- Maintain cultural accuracy
- Scale the application

Kiro accelerated development significantly by helping with architecture, code generation, integration, and documentation. The result is a production-ready application that showcases the power of context-aware AI.

## Resources

- **GitHub Repository**: [Link to your repository]
- **Strands Agents Documentation**: [Link]
- **Streamlit Documentation**: [Link]
- **Project README**: See README.md in the repository

## Author

[Your Name]
AI for Bharat Workshop 5 Participant

---

*This blog post was written as part of the AI for Bharat Workshop 5 assignment on "The Local Guide".*

