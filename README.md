# Mumbai Street Food Guide - The Local Guide

A local guide application that helps users discover and understand Mumbai's vibrant street food culture. This application uses AI (powered by Strands Agents) with custom local context to provide personalized recommendations, explain local slang, suggest locations, and share cultural insights about Mumbai's street food.

## 🎯 Project Overview

This project addresses the Week 5 assignment theme "The Local Guide" by building an AI-powered tool that understands Mumbai's specific food culture, local slang, and street food nuances. The application uses a custom context file (`product.md`) in the `.kiro` directory to teach the AI about local Mumbai culture.

## ✨ Features

- **Food Recommendations**: Get personalized street food recommendations based on budget, location, and preferences
- **Local Slang Translation**: Understand Mumbai-specific terms like "pav", "bhaji", "thela", etc.
- **Location Suggestions**: Find the best street food areas in Mumbai (Juhu, Chowpatty, Mohammed Ali Road, etc.)
- **Price Information**: Get current price ranges for different street food items
- **Cultural Context**: Learn about the cultural significance and history of Mumbai's street food
- **Dietary Options**: Find vegetarian, vegan, and Jain food options
- **Spice Level Guidance**: Get warnings and recommendations about spice levels
- **Food Combinations**: Discover popular food pairings (e.g., Vada Pav + Cutting Chai)

## 🏗️ Architecture

The application uses:
- **Streamlit**: For the web interface
- **Strands Agents**: For AI-powered conversations
- **Memory Tools**: To store and retrieve local context
- **Custom Context File**: `.kiro/product.md` contains comprehensive Mumbai street food knowledge

## 📁 Project Structure

```
kiro-local-guide/
├── .kiro/
│   └── product.md          # Local Mumbai context and knowledge
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- pip package manager
- AWS credentials configured (for Strands Agents)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd kiro-local-guide
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up AWS credentials (required for Strands Agents):
```bash
aws configure
```

### Running the Application

Start the Streamlit application:
```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## 💬 Usage Examples

Ask the guide questions like:

- "What's the best street food for breakfast in Mumbai?"
- "Tell me about Vada Pav and where to find the best one"
- "I have ₹100, what can I eat?"
- "What does 'pav' mean?"
- "I'm vegetarian, what are my options?"
- "What's the difference between Bhel Puri and Sev Puri?"
- "Where should I go for street food near Juhu?"
- "What's a good food combination to try?"

## 🎓 How Kiro Accelerated Development

Kiro (the AI assistant) was instrumental in building this application:

1. **Context Understanding**: Kiro helped structure the comprehensive `product.md` file with Mumbai's food culture, ensuring all local nuances were captured
2. **Code Generation**: Kiro generated the Streamlit application code with proper UI components and chat interface
3. **Integration**: Kiro helped integrate Strands Agents with the custom context file, ensuring the AI could access and use local knowledge
4. **Error Handling**: Kiro suggested robust error handling and user experience improvements
5. **Documentation**: Kiro helped create clear documentation and usage examples

The `.kiro/product.md` file serves as the "brain" of the application, teaching the AI about:
- Popular street food items and their cultural significance
- Local slang and terms
- Popular food areas and locations
- Price ranges and timing
- Dietary considerations
- Cultural etiquette

## 🔧 Technical Details

### Custom Context Integration

The application loads the local context from `.kiro/product.md` and:
1. Injects it into the AI agent's system message
2. Stores it in memory for retrieval during conversations
3. Uses it to provide contextually relevant responses

### AI Agent Configuration

The Strands Agent is configured with:
- Memory tools for context storage and retrieval
- Custom system message with Mumbai food culture knowledge
- Conversational tone optimized for food recommendations

## 📝 Assignment Requirements

✅ **GitHub Repository**: Complete project code with all files  
✅ **/.kiro directory**: Included at root with `product.md` (NOT in .gitignore)  
✅ **Technical Blog Post**: Ready for AWS Builder Center publication  
✅ **Local Context**: Comprehensive Mumbai street food knowledge in `product.md`  
✅ **Working Application**: Functional Streamlit app with AI-powered recommendations  

## 🎯 Future Enhancements

Potential improvements:
- Add image support for food items
- Integrate with maps API for location directions
- Add user reviews and ratings
- Support for multiple cities
- Voice input/output
- Multi-language support

## 📄 License

This project is created for educational purposes as part of the AI for Bharat Workshop 5.

## 🙏 Acknowledgments

- Strands Agents framework for AI capabilities
- Mumbai's vibrant street food culture for inspiration
- AI for Bharat Workshop for the learning opportunity

---

**Note**: This application requires AWS credentials to be configured for Strands Agents to work properly. Make sure you have valid AWS credentials set up before running the application.

