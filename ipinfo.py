from flask import Flask, jsonify
import requests

app = Flask(__name__)

# Function to safely fetch data
def safe_fetch(url):
    try:
        r = requests.get(url, timeout=5)
        return r.json()
    except:
        return {"error": "Unable to fetch from source"}

@app.route("/ip/<ip>", methods=["GET"])
def ip_lookup(ip):
    sources = [
        {
            "name": "Result 1 (ipapi.co)",
            "url": f"https://ipapi.co/{ip}/json/"
        },
        {
            "name": "Result 2 (ipwho.is)",
            "url": f"https://ipwho.is/{ip}"
        },
        {
            "name": "Result 3 (ip-api.com)",
            "url": f"http://ip-api.com/json/{ip}"
        }
    ]

    results = []

    for src in sources:
        data = safe_fetch(src["url"])
        results.append({
            "source": src["name"],
            "data": data
        })

    return jsonify({
        "ip": ip,
        "results": results
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)