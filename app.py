from flask import Flask, render_template, request, jsonify
import csv
import requests
import os

app = Flask(__name__)

# Load dataset using built-in csv module
waste_dict = {}
try:
    with open('waste_data.csv', mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            waste_dict[row['item'].lower()] = row['category']
except Exception as e:
    print(f"Error loading CSV: {e}")

# We'll use an environment variable for the API key, but for simplicity, allow placeholder
OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "your_api_key_here")

def get_llm_guidance(item, category):
    """Call LLM API to get recycling guidance."""
    if OPENROUTER_API_KEY == "your_api_key_here":
        return "Please set your OPENROUTER_API_KEY to get AI-generated recycling guidance."
    
    prompt = f"The user wants to dispose of '{item}', which is classified as '{category}'. Briefly provide: 1. Recycling steps. 2. Environmental impact if not recycled. 3. Quick tips."
    
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": "google/gemini-pro", # Can change model as needed
        "messages": [{"role": "user", "content": prompt}]
    }
    
    try:
        response = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=data)
        response_json = response.json()
        return response_json['choices'][0]['message']['content']
    except Exception as e:
        return f"Error connecting to LLM: {str(e)}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    item_name = data.get('item', '').strip().lower()
    
    if not item_name:
        return jsonify({"error": "Please provide an item name."}), 400
    
    # Simple classification lookup
    category = waste_dict.get(item_name, "unknown")
    
    if category == "unknown":
        # Check partial match
        for key in waste_dict.keys():
            if key in item_name or item_name in key:
                category = waste_dict[key]
                break
                
    if category == "unknown":
         return jsonify({"item": item_name, "category": "unknown", "guidance": "Sorry, this item is not in our database. Please try items like 'plastic bottle' or 'banana peel'."})
    
    # Get LLM Guidance
    guidance = get_llm_guidance(item_name, category)
    
    return jsonify({
        "item": item_name,
        "category": category.capitalize(),
        "guidance": guidance
    })

if __name__ == '__main__':
    # Use port 5000 and allow external connections (0.0.0.0) for Docker
    app.run(host='0.0.0.0', port=5000, debug=True)
