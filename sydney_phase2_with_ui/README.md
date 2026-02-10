
# Sydney AI Marketing Manager - Phase 2

## Setup Instructions

### 1. Create Virtual Environment (Python 3.10)
python -m venv venv
source venv/bin/activate  (Linux/Mac)
venv\Scripts\activate     (Windows)

### 2. Install Requirements
pip install -r requirements.txt

### 3. Configure Environment
Rename .env.example to .env and add your:
- GROQ_API_KEY
- TAVILY_API_KEY (optional)
- MySQL credentials

### 4. Create MySQL Database
CREATE DATABASE sydney_marketing;

### 5. Run Server
uvicorn main:app --reload

### 6. Test API
POST http://127.0.0.1:8000/generate-post

Body:
{
    "topic": "AI in marketing 2026",
    "platform": "linkedin",
    "length": "medium"
}

