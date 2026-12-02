from flask import Flask, jsonify
app = Flask(__name__)
orders = [{"id": 1, "user_id": 1, "product_id": 1, "status": "placed"}]

@app.route('/')
def home():
    return jsonify({"service": "Order Service", "status": "running"})

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/orders')
def get_orders():
    return jsonify(orders)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003)