from flask import Flask, render_template, jsonify
import threading
import time
from sensor_reader import read_sensors
from alert_checker import check_alerts
from db_handler import insert_data, get_latest_data

app = Flask(__name__)

def sensor_loop():
    while True:
        data = read_sensors()
        data['alert'] = check_alerts(data)
        insert_data(data)
        time.sleep(5)

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/data')
def api_data():
    data = get_latest_data()
    return jsonify(data)

if __name__ == '__main__':
    thread = threading.Thread(target=sensor_loop)
    thread.daemon = True
    thread.start()
    app.run(host='0.0.0.0', port=5000)
