# ✈️ AI Travel Planner Agent

An AI-powered travel planning application built using **Python, LangGraph, Groq LLM, Tavily Search API, AviationStack API and Streamlit**.

The application helps users plan trips by gathering flight information, searching for hotels, generating personalized itineraries and estimating travel budgets.

## 🚀 Features

- **AI-Powered Travel Planning:** Generates personalized travel plans based on user requirements.
- **Flight Search:** Fetches flight information using AviationStack API.
- **Hotel Search:** Searches for hotel and accommodation information using Tavily.
- **Smart Itinerary Generation:** Creates day-wise travel itineraries using Groq LLM.
- **Budget Estimation:** Provides approximate travel expenses and budget breakdowns.
- **Interactive Chat Assistant:** Allows users to interact with the AI travel assistant.
- **Persistent State:** Uses PostgreSQL Checkpointer to maintain LangGraph state.
- **Streamlit Frontend:** Provides a simple and interactive user interface.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| LangGraph | AI agent workflow orchestration |
| Groq LLM | AI-powered response generation |
| Tavily API | Web search for hotel information |
| AviationStack API | Flight information |
| PostgreSQL | Persistent state management |
| Streamlit | Frontend development |

## 🧠 Project Workflow

```text
             User Input
                 |
                 v
          Streamlit Frontend
                 |
                 v
           LangGraph Workflow
                 |
                 v
            Flight Agent
                 |
          AviationStack API
                 |
                 v
             Hotel Agent
                 |
             Tavily API
                 |
                 v
          Itinerary Agent
                 |
              Groq LLM
                 |
                 v
            Final Agent
                 |
              Groq LLM
                 |
                 v
          Final Travel Plan
                 |
                 v
          Streamlit Frontend
```

## 📂 Project Structure

```text
AI-Travel-Planner-Agent/
│
├── app.py
├── main.py
├── test_flight.py
├── requirements.txt
├── pyproject.toml
├── uv.lock
├── .gitignore
│
└── tools/
    ├── flight_tool.py
    └── tavily_tool.py
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ABHISHEKJANAGAL/AI-Travel-Planner-Agent.git
```

### 2. Navigate to the Project Folder

```bash
cd AI-Travel-Planner-Agent
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your API keys and database connection details:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
AVIATION_STACK=your_aviationstack_api_key
DATABASE_URL=your_postgresql_connection_string
```

Never upload your `.env` file or expose your API keys publicly.

### 6. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🔑 Required API Services

- [Groq](https://console.groq.com/) – LLM API access.
- [Tavily](https://tavily.com/) – Web search API.
- [AviationStack](https://aviationstack.com/) – Flight information API.
- PostgreSQL – Database for LangGraph checkpoint persistence.

## 📌 Important Notes

- Flight information depends on AviationStack API availability and response data.
- Flight fares, future schedules and ticket availability are not guaranteed.
- Hotel prices and availability should be verified before booking.
- This application provides travel planning assistance; it does not directly book flights or hotels.
- API keys and PostgreSQL credentials must be configured locally.

## 🎯 Project Objective

The main objective of this project is to explore how multiple AI agents can work together using LangGraph to build a practical AI-powered travel planning application.

## 👨‍💻 Author

**Abhishek Jangal**

- GitHub: https://github.com/ABHISHEKJANAGAL
- LinkedIn: https://www.linkedin.com/in/abhishek-janagal-4a44a724a

---

**Built with Python, LangGraph, Groq and Streamlit.**


## 📸 Project Screenshots

### 🏠 Home Page
![Home Page](Screenshot/homepage.png)

### 🤖 AI Assistant
![AI Assistant](Screenshot/AI_assistant.png)

### 🧳 My Trips
![My Trips](Screenshot/my_trips.png)
