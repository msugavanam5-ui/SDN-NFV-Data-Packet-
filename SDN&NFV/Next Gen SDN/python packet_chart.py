import matplotlib.pyplot as plt
import random
import time

# Store Data
packet_ids = []
send_times = []
receive_times = []
delay_values = []

# Inject 15 Packets
for packet in range(1, 16):

    # Packet Send Time
    send_time = time.time()

    # Simulated Network Delay
    latency = random.uniform(0.01, 0.05)

    time.sleep(latency)

    # Packet Receive Time
    receive_time = time.time()

    # Delay in ms
    delay_ms = (receive_time - send_time) * 1000

    # Store Values
    packet_ids.append(packet)

    send_times.append(send_time)

    receive_times.append(receive_time)

    delay_values.append(round(delay_ms, 2))

    # Console Output
    print(f"""
    =====================================

    Packet ID : {packet}

    Send Time :
    {round(send_time, 6)}

    Receive Time :
    {round(receive_time, 6)}

    Delay :
    {round(delay_ms, 2)} ms

    =====================================
    """)

# Create Chart
plt.figure(figsize=(12, 6))

plt.plot(
    packet_ids,
    delay_values,
    marker='o',
    linewidth=2,
    label='Packet Delay (ms)'
)

# Labels
plt.title(
    "Real-Time Packet Send/Receive Delay"
)

plt.xlabel("Packet ID")

plt.ylabel("Delay (ms)")

plt.grid(True)

plt.legend()

# Show Delay Values on Graph
for i, value in enumerate(delay_values):

    plt.text(
        packet_ids[i],
        delay_values[i] + 0.5,
        str(delay_values[i]) + " ms"
    )

# Show Chart
plt.show()