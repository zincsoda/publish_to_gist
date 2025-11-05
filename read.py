import requests
import json
import sys
import os

# --- CONFIGURATION ---
# Load configuration from config.json
config_path = os.path.join(os.path.dirname(__file__), "config.json")
try:
    with open(config_path, "r") as f:
        config = json.load(f)
        GIST_ID = config.get("GIST_ID")
        FILENAME = config.get("FILENAME", "message.json")
    
    if not GIST_ID:
        print("❌ Error: GIST_ID must be set in config.json")
        print("Please copy config.example.json to config.json and update it with your values")
        sys.exit(1)
except FileNotFoundError:
    print("❌ Error: config.json not found")
    print("Please copy config.example.json to config.json and update it with your values")
    sys.exit(1)
except json.JSONDecodeError:
    print("❌ Error: Invalid JSON in config.json")
    sys.exit(1)

# --- READ GIST ---
# Since the gist is publicly accessible, we don't need authentication
url = f"https://api.github.com/gists/{GIST_ID}"

try:
    response = requests.get(url)
    
    if response.status_code == 200:
        gist_data = response.json()
        files = gist_data.get("files", {})
        
        if FILENAME in files:
            file_content = files[FILENAME].get("content", "")
            try:
                message_data = json.loads(file_content)
                message = message_data.get("message", "")
                
                if message:
                    print("✅ Message from gist:")
                    print(message)
                else:
                    print("⚠️  No message found in the gist file")
            except json.JSONDecodeError:
                print("❌ Error: Invalid JSON in gist file")
                print(f"Raw content: {file_content}")
        else:
            print(f"❌ Error: File '{FILENAME}' not found in gist")
            print(f"Available files: {', '.join(files.keys())}")
    elif response.status_code == 404:
        print("❌ Error: Gist not found. Please check your GIST_ID in config.json")
    else:
        print(f"❌ Error: Failed to read gist (Status: {response.status_code})")
        print(response.text)
        
except requests.exceptions.RequestException as e:
    print(f"❌ Error: Failed to connect to GitHub API: {e}")
    sys.exit(1)

