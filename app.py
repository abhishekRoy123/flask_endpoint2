from flask import Flask, jsonify
import threading, time, random

app = Flask(__name__)

data = {"temperature": None, "humidity": None}

def update_values():
    while True:
        data["temperature"] = round(random.uniform(20.0, 30.0), 2)
        data["humidity"] = round(random.uniform(40.0, 60.0), 2)
        print(f"Updated: {data}")
        time.sleep(10)

@app.route("/values", methods=["GET"])
def get_values():
    return jsonify(data)

if __name__ == "__main__":
    thread = threading.Thread(target=update_values, daemon=True)
    thread.start()
    # Local dev only
    app.run(debug=True, host="0.0.0.0", port=5000)
