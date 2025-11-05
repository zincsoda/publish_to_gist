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
        GITHUB_TOKEN = config.get("GITHUB_TOKEN")
        GIST_ID = config.get("GIST_ID")
        FILENAME = config.get("FILENAME", "message.json")
    
    if not GITHUB_TOKEN or not GIST_ID:
        print("❌ Error: GITHUB_TOKEN and GIST_ID must be set in config.json")
        print("Please copy config.example.json to config.json and update it with your values")
        sys.exit(1)
except FileNotFoundError:
    print("❌ Error: config.json not found")
    print("Please copy config.example.json to config.json and update it with your values")
    sys.exit(1)
except json.JSONDecodeError:
    print("❌ Error: Invalid JSON in config.json")
    sys.exit(1)

# Get message from command line argument
if len(sys.argv) < 2:
    print("❌ Error: Please provide a message as a command-line argument")
    print("Usage: python publish.py \"Your message here\"")
    sys.exit(1)

message_content = sys.argv[1]

# The new message to set on your signage
new_message = {
    "message": message_content
}

# --- UPDATE GIST ---
url = f"https://api.github.com/gists/{GIST_ID}"
headers = {
    "Authorization": f"token {GITHUB_TOKEN}",
    "Accept": "application/vnd.github+json"
}
payload = {
    "files": {
        FILENAME: {
            "content": json.dumps(new_message, indent=2)
        }
    }
}

response = requests.patch(url, headers=headers, json=payload)

if response.status_code == 200:
    print("✅ Gist updated successfully!")
else:
    print("❌ Failed to update gist:", response.status_code, response.text)
