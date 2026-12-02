from flask import Flask, jsonify
app = Flask(__name__)
users = [{"id": 1, "name": "Priya", "email": "priya@gmail.com"}]

@app.route('/')
def home():
    return jsonify({"service": "User Service", "status": "running"})

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/users')
def get_users():
    return jsonify(users)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)