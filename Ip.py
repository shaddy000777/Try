from flask import Flask, request
from datetime import datetime

app = Flask(__name__)

# File where incoming IP logs will be saved
LOG_FILE = "ip_log.txt"

@app.route('/')
def catch_ip():
    # Check if request went through a reverse proxy/CDN
    if request.headers.getlist("X-Forwarded-For"):
        client_ip = request.headers.getlist("X-Forwarded-For")[0].split(',')[0].strip()
    else:
        client_ip = request.remote_addr

    user_agent = request.headers.get('User-Agent', 'Unknown')
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_entry = f"[{timestamp}] IP: {client_ip} | User-Agent: {user_agent}\n"
    
    # Save to log file
    with open(LOG_FILE, "a") as f:
        f.write(log_entry)

    # Console output
    print(f"Captured connection: {log_entry.strip()}")

    # Display a simple landing page or image to the visitor
    return "<h1>404 Not Found</h1>", 404

if __name__ == '__main__':
    # Runs locally on port 5000
    app.run(host='0.0.0.0', port=5000)
