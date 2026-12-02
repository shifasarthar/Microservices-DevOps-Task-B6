from flask import Flask, jsonify
app = Flask(__name__)
products = [{"id": 1, "name": "Laptop", "price": 75000}]

@app.route('/')
def home():
    return jsonify({"service": "Product Service", "status": "running"})

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/products')
def get_products():
    return jsonify(products)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)