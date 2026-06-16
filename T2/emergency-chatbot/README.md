🚨 Emergency Response Chatbot - Rasa + Streamlit Implementation
📋 Project Overview
An advanced crisis-response conversational system designed to assist citizens during natural disasters and emergencies. The chatbot provides verified guidance, adaptive information retrieval, location-specific alerts, and seamless escalation to human operators using modern NLP techniques and conversational AI.

🎯 Key Features
Multi-scenario Support: Earthquake, flood, wildfire, medical emergencies

Intelligent Risk Assessment: Adaptive multi-turn questioning to evaluate severity

Location-Based Services: Shelter finding, evacuation routes, local alerts

Human Operator Escalation: Seamless handover with full context preservation

Real-time Information: Integration with emergency APIs and data sources

Responsive UI: Streamlit frontend optimized for emergency situations

Safety-First Design: Verified information, misinformation prevention, ethical data handling

🏗️ System Architecture
text
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Streamlit     │────▶│   Rasa Actions  │────▶│  External APIs  │
│    Frontend     │◀────│    Server       │◀────│ (Shelters, Maps)│
│  (Port: 8501)   │     │   (Port: 5055)  │     │                 │
└─────────────────┘     └─────────────────┘     └─────────────────┘
         │                       │
         └───────────────────────┘
         │   Rasa Core Server    │
         │     (Port: 5005)      │
         └───────────────────────┘
📦 Prerequisites
System Requirements
Python 3.8 or higher

4GB RAM minimum (8GB recommended)

2GB free disk space

Required Software
Python 3.8+

Git

Virtual Environment tool (venv or conda)

🚀 Quick Installation
Method 1: One-line Setup (Recommended)
bash
# Clone and setup in one command
git clone https://github.com/username/emergency-chatbot.git && cd emergency-chatbot && python setup.py
Method 2: Step-by-Step Manual Setup
Clone the repository

bash
git clone https://github.com/username/emergency-chatbot.git
cd emergency-chatbot
Create and activate virtual environment

bash
# For Windows
python -m venv venv
venv\Scripts\activate

# For macOS/Linux
python3 -m venv venv
source venv/bin/activate
Install dependencies

bash
pip install -r requirements.txt
Train the Rasa model

bash
rasa train
🏃 Running the Application
Option 1: Run All Services Together (Recommended for Development)
bash
# Start the complete system
python run_all.py
This will start:

Rasa Action Server on port 5055

Rasa Core Server on port 5005

Streamlit Frontend on port 8501

Option 2: Run Services Individually
Terminal 1: Start Rasa Action Server
bash
rasa run actions --port 5055
Terminal 2: Start Rasa Core Server
bash
rasa run --model models --enable-api --cors "*" --port 5005
Terminal 3: Start Streamlit Frontend
bash
streamlit run app.py
Option 3: Docker Deployment
bash
# Build Docker image
docker build -t emergency-chatbot .

# Run container
docker run -p 8501:8501 -p 5005:5005 -p 5055:5055 emergency-chatbot
🔧 Configuration
Environment Variables
Create a .env file in the root directory:

env
# API Keys (for production)
FEMA_API_KEY=your_fema_key_here
WEATHER_API_KEY=your_weather_key_here
GOOGLE_MAPS_API_KEY=your_google_maps_key_here

# Application Settings
DEBUG_MODE=False
LOG_LEVEL=INFO
ENABLE_ANALYTICS=True
MAX_RESPONSE_TIME=3

# Database (optional)
DATABASE_URL=sqlite:///emergency.db
Rasa Configuration
Edit config.yml to adjust:

NLP Pipeline: Enable/disable components

Policies: Adjust training parameters

Fallback Settings: Change confidence thresholds

Streamlit Configuration
Edit app.py to modify:

UI colors and themes

Emergency contact information

Default location settings

📁 Project Structure
text
emergency-chatbot/
├── actions/                    # Rasa custom actions
│   ├── actions.py             # Core action implementations
│   └── __init__.py
├── data/                      # Rasa training data
│   ├── nlu.yml               # Intent and entity definitions
│   ├── rules.yml             # Conversation rules
│   ├── stories.yml           # Dialogue flows
│   └── domain.yml            # Domain configuration
├── models/                    # Trained Rasa models
├── tests/                     # Test files
│   ├── test_nlu.py
│   ├── test_stories.py
│   └── test_actions.py
├── app.py                     # Streamlit frontend
├── requirements.txt          # Python dependencies
├── config.yml                # Rasa configuration
├── endpoints.yml             # Rasa endpoints
├── credentials.yml           # Rasa credentials
├── run_all.py               # Combined launcher
├── setup.py                 # Setup script
├── Dockerfile               # Docker configuration
├── .env.example             # Environment template
└── README.md                # This file
🧪 Testing
1. NLU Testing
bash
# Test intent classification
rasa test nlu --nlu data/nlu.yml --cross-validation

# Test specific intents
python tests/test_nlu.py
2. Dialogue Testing
bash
# Test conversation flows
rasa test core --stories data/stories.yml

# Run interactive testing
rasa interactive
3. Unit Tests
bash
# Run all tests
python -m pytest tests/

# Run specific test module
python -m pytest tests/test_actions.py -v
4. End-to-End Testing
bash
# Test complete flow
python tests/e2e_test.py

# Load testing
python tests/load_test.py --users 50 --duration 60
🔌 API Integration
External Services Supported
FEMA API: Shelter locations and emergency data

OpenStreetMap: Geographic routing and mapping

Weather APIs: Real-time weather alerts

Emergency Services: Location-based dispatch

Adding New APIs
Add API credentials to .env

Create new action in actions/

Update domain configuration

Add training examples

Example API integration:

python
class ActionGetWeatherAlerts(Action):
    def run(self, dispatcher, tracker, domain):
        location = tracker.get_slot("user_location")
        # Call weather API
        alerts = weather_api.get_alerts(location)
        # Process and return response
🚢 Deployment
Cloud Deployment Options
Option A: HuggingFace Spaces (Free Tier)
bash
# Push to HuggingFace
git push huggingface main
Option B: Heroku
bash
# Create Heroku app
heroku create emergency-chatbot

# Deploy
git push heroku main
Option C: AWS Elastic Beanstalk
bash
# Initialize EB
eb init -p python-3.8 emergency-chatbot

# Deploy
eb deploy
Option D: Azure App Service
bash
# Create webapp
az webapp up --name emergency-chatbot --runtime PYTHON:3.8
Production Considerations
Enable SSL/TLS for secure communications

Implement rate limiting to prevent abuse

Set up monitoring with Prometheus/Grafana

Configure backup for conversation logs

Enable logging for audit trails
