from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import time
import random

app = Flask(__name__)
socketio = SocketIO(app)

@app.route('/')
def index():
    return render_template('index.html')

# Simulate a "Timed" Packet Send
@socketio.on('send_packet')
def handle_packet(data):
    # TBN Logic: Attach a precision timestamp
    send_time = time.time()
    
    # Simulate Network Latency (SDN/NFV overhead)
    latency = random.uniform(0.01, 0.05) 
    time.sleep(latency)
    
    receive_time = time.time()
    processing_delay = receive_time - send_time

    # Send back to Web UI for visualization
    emit('receive_packet', {
        'packet_id': data['id'],
        'sent_at': send_time,
        'received_at': receive_time,
        'delay_ms': round(processing_delay * 1000, 2),
        'payload': data['content']
    })

if __name__ == '__main__':
    socketio.run(app, debug=True, use_reloader=False)