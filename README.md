# Next Step Coach

An AI-powered learning companion that helps you know exactly what to learn next. Next Step Coach analyzes your skills, goals, and learning patterns to recommend the highest-impact next step.

## Features

- **Smart Recommendations** - Personalized learning paths based on your progress and goals
- **Gap Analysis** - Identifies weak spots before they slow you down
- **Practice Scenarios** - Real-world exercises matched to your skill level
- **Curated Resources** - Exact video snippets, articles, and courses that matter
- **Learning Map** - Visual knowledge graph showing concept dependencies
- **Analytics Dashboard** - Track your mastery over time
- **CoachPilot Chatbot** - AI assistant that helps you with:
  - Skills to learn next
  - Identifying weak areas
  - Resource recommendations
  - Personalized study plans

## Tech Stack

- **Framework**: FastAPI (Python)
- **Templates**: Jinja2
- **Styling**: Custom CSS (Dark Theme)
- **AI**: Google Gemini API (optional)
- **Interactivity**: Alpine.js + HTMX

## Getting Started

### Prerequisites

- Python 3.10+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/afeef06/next-step-coach.git

# Navigate to project directory
cd next-step-coach

# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file (optional - for AI features)
copy .env.example .env  # Windows
# cp .env.example .env  # macOS/Linux

# Start the server
python main.py
```

The application will be available at `http://localhost:8000`

## API Documentation

Visit `http://localhost:8000/docs` for interactive API documentation (Swagger UI).

### Key Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Dashboard page |
| `/map` | GET | Learning map page |
| `/resources` | GET | Resources page |
| `/practice` | GET | Practice scenarios page |
| `/analytics` | GET | Analytics page |
| `/profile` | GET | Profile page |
| `/api/learners` | GET | Get all learners |
| `/api/learners/{id}` | GET | Get learner by ID |
| `/api/chat` | POST | Chat with CoachPilot AI |
| `/health` | GET | Health check |

## Project Structure

```
├── backend/
│   ├── main.py              # FastAPI application
│   ├── models.py            # Pydantic models
│   ├── data.py              # Sample learner data + persistence
│   ├── chatbot.py           # Gemini AI integration
│   ├── requirements.txt     # Python dependencies
│   ├── .env.example         # Environment variables template
│   ├── templates/           # Jinja2 HTML templates
│   │   ├── base.html        # Base layout with sidebar
│   │   ├── dashboard.html   # Dashboard page
│   │   ├── learning_map.html
│   │   ├── resources.html
│   │   ├── practice.html
│   │   ├── analytics.html
│   │   └── profile.html
│   └── static/
│       └── css/
│           └── style.css    # Application styles
```

## Sample Learners

The app includes three sample learner profiles:

1. **Sarah Chen** - Product Manager learning SQL for Product Analytics
2. **Marcus Johnson** - Software Engineer learning System Design
3. **Priya Sharma** - Financial Analyst learning Python

## Environment Variables

### backend/.env

```env
GEMINI_API_KEY=your_gemini_api_key
USE_AI=false  # Set to "true" to enable AI responses
```

## License

MIT
