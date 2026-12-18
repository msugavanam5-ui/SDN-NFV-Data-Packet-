from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import random
import time

app = Flask(__name__)

socketio = SocketIO(app)

# Store Previous Delay
previous_delay = 0


@app.route('/')
def home():

    return render_template('prediction.html')


# Real-Time Prediction System
@socketio.on('predict_packet')
def predict_packet(data):

    global previous_delay

    # Packet Send Time
    send_time = time.time()

    # Simulated Delay
    latency = random.uniform(0.01, 0.05)

    time.sleep(latency)

    # Packet Receive Time
    receive_time = time.time()

    # Actual Delay
    actual_delay_ms = (
        receive_time - send_time
    ) * 1000

    # Prediction Algorithm
    predicted_delay_ms = (
        actual_delay_ms + previous_delay
    ) / 2

    # Prediction Accuracy
    accuracy = 100 - abs(
        actual_delay_ms - predicted_delay_ms
    )

    # Update Previous Delay
    previous_delay = actual_delay_ms

    # Send Real-Time Prediction Data
    emit('prediction_result', {

        'packet_id': data['id'],

        'actual_delay_ms':
            round(actual_delay_ms, 2),

        'predicted_delay_ms':
            round(predicted_delay_ms, 2),

        'prediction_accuracy':
            round(accuracy, 2),

        'send_time':
            round(send_time, 6),

        'receive_time':
            round(receive_time, 6)

    })


if __name__ == '__main__':

    socketio.run(
        app,
        debug=True,
        use_reloader=False
    )