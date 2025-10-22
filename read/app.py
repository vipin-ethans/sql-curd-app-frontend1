from flask import Flask, jsonify
from shared.db_config import get_connection

app = Flask(__name__)

@app.route('/read', methods=['GET'])
def read_users():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(users), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

