# AI-Powered Waste Classification with LLM-Based Recycling Assistant

![Project Banner](https://via.placeholder.com/800x200?text=AI+Waste+Classifier)

## 📌 Project Description
This project is a simple, lightweight web application built with Python (Flask) that helps users properly classify and dispose of waste. It uses a clean UI to take text input of a waste item, matches it against a dataset to determine its category (e.g., Plastic, Organic, Metal), and leverages a Large Language Model (LLM) to generate specific recycling steps and environmental impact guidance.

## 🚀 Features
- **Text-Based Classification:** Instantly classify common items.
- **LLM Integration:** Connects to AI to provide actionable recycling tips.
- **Modern UI:** Clean, responsive, and intuitive design.
- **Dockerized:** Easily reproducible and deployable via Docker.
- **Beginner Friendly:** Clear, commented code structure without complex ML pipelines.

## 📂 Project Structure
```text
waste_assistant/
│
├── app.py                 # Flask application and backend logic
├── waste_data.csv         # Local dataset for simple classification
├── requirements.txt       # Python dependencies
├── Dockerfile             # Docker container setup
├── README.md              # Project documentation
├── research_paper.md      # Academic paper draft
├── static/
│   └── style.css          # UI styling
└── templates/
    └── index.html         # Frontend interface
```

## 🛠️ Setup Instructions

### Prerequisites
- Python 3.9+
- An API Key from OpenRouter (Optional, for LLM guidance)
- Docker (Optional, if running via container)

### Method 1: Running Locally (Standard)

1. **Clone or Download the Project**
   Navigate to the project folder.
   ```bash
   cd waste_assistant
   ```

2. **Set up a Virtual Environment (Recommended)**
   ```bash
   python -m venv venv
   # On Windows: venv\Scripts\activate
   # On macOS/Linux: source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set your LLM API Key (Optional but recommended)**
   ```bash
   # On Windows (Command Prompt)
   set OPENROUTER_API_KEY=your_api_key_here

   # On macOS/Linux
   export OPENROUTER_API_KEY="your_api_key_here"
   ```

5. **Run the Application**
   ```bash
   python app.py
   ```

6. **Test the App**
   Open your browser and navigate to: `http://127.0.0.1:5000`

---

### Method 2: Running with Docker

1. **Build the Docker Image**
   ```bash
   docker build -t waste-classifier-app .
   ```

2. **Run the Docker Container**
   ```bash
   docker run -d -p 5000:5000 -e OPENROUTER_API_KEY="your_api_key_here" waste-classifier-app
   ```

3. **Test the App**
   Open your browser and navigate to: `http://127.0.0.1:5000`

## 🧪 Testing the Application
1. Go to the homepage.
2. In the input box, type an item from the dataset, for example: `plastic bottle`.
3. Click **Classify**.
4. The system will categorize it as **Plastic** and display AI-generated recycling steps.
5. Try an unknown item like `laptop` to see the error handling.
