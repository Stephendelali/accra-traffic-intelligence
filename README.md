# 🚦 Accra Traffic Intelligence

A real-time traffic data platform focused on Accra, Ghana.  
This project fetches live traffic incidents and congestion data using the TomTom Traffic API and exposes it for analysis and future visualization.

---

## 🎯 Project Objective

Build a production-style backend system that:

- Collects real-time traffic data for Accra
- Enables congestion monitoring and analysis
- Supports future forecasting and route intelligence
- Demonstrates backend engineering and data engineering skills
- Serves as a portfolio-grade project for real-world systems development

---

## 🌍 Why This Project Matters

Traffic congestion is a growing challenge in Accra, affecting productivity, safety, and economic activity.  
This project aims to provide a foundation for:

- Understanding traffic patterns
- Identifying congestion hotspots
- Supporting data-driven urban mobility decisions
- Building intelligent transport applications

---

## ⚙️ Tech Stack

**Backend**
- Python
- Requests
- python-dotenv
- TomTom Traffic API

**Planned**
- FastAPI (REST API layer)
- PostgreSQL / SQLite (data storage)
- React (dashboard visualization)
- Pandas / Scikit-learn (analytics & forecasting)

---

## 🚀 Current Features

- ✅ Fetch live traffic incidents within a bounding box
- ✅ Download real-time traffic flow tiles (visual congestion maps)
- ✅ Automatic tile coordinate calculation
- ✅ Environment-based API key protection
- ⏳ REST API endpoints (in progress)
- ⏳ Historical data storage
- ⏳ Analytics and congestion trends
- ⏳ Interactive dashboard
- ⏳ Traffic prediction models

---

## 🗂 Project Structure

accra-traffic-intelligence/
│
├── app/
│ ├── traffic.py # Main traffic data logic
│ └── services/ # Future service modules
│
├── .env.example # Environment variable template
├── .gitignore
├── requirements.txt
├── README.md
└── venv/ # Local only (not committed)


---

## 🛠️ Setup Instructions

### 1. Clone repository

```bash
git clone https://github.com/Stephendelali/accra-traffic-intelligence.git
cd accra-traffic-intelligence
```

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate
````

### 3. Install dependencies
```bash
TOMTOM_API_KEY=your_api_key_here
```

### 4. Configure environment variables
## Create a .env file in the project root:

```bash
TOMTOM_API_KEY=your_api_key_here
```
You can obtain a free API key from the TomTom Developer Portal.


### 5. Run the application
```bash
python app/traffic.py
```

## 🤝 Contributions

Contributions, suggestions, and improvements are welcome.
Feel free to open issues or submit pull requests.

## 👨‍💻 Author

Amankwa Stephen
Statistics & Computer Science Student
Backend Engineering | Data Science | AI



