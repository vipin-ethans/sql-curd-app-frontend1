from flask import Flask, request, jsonify
from shared.db_config import get_connection

app = Flask(__name__)

@app.route('/update/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.json
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET name=%s, email=%s WHERE id=%s", (data['name'], data['email'], user_id))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({'message': 'User updated'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

