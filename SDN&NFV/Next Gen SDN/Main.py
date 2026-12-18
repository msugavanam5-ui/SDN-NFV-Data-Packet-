import time
import uuid
import random
import threading
import queue
from datetime import datetime

# --- CONFIGURATION & CONSTANTS ---
PRIORITY_MAP = {"HIGH": 0.01, "MEDIUM": 0.05, "LOW": 0.1} # Target Latency in seconds
TOTAL_PACKETS_TO_SIMULATE = 50

class NextGenNetwork:
    def __init__(self):
        self.packet_queue = queue.PriorityQueue()
        self.processed_count = 0
        self.total_jitter = 0
        self.lock = threading.Lock()
        self.is_running = True

    def sdn_controller_logic(self, packet_id, priority):
        """
        SDN Layer: Decouples control from hardware.
        Determines the 'Flow Rule' based on packet priority.
        """
        arrival_time = time.time()
        # SDN adds the packet to a prioritized schedule
        priority_val = 1 if priority == "HIGH" else 2 if priority == "MEDIUM" else 3
        self.packet_queue.put((priority_val, arrival_time, packet_id, priority))

    def nfv_service_node(self):
        """
        NFV Layer: Virtualized Network Function (VNF) processing.
        Simulates a Virtual Firewall or Deep Packet Inspection (DPI).
        """
        print(f"[{datetime.now().strftime('%H:%M:%S')}] VNF Service Instance Started...")
        
        while self.is_running or not self.packet_queue.empty():
            try:
                prio_val, arrival, p_id, p_type = self.packet_queue.get(timeout=2)
                
                # --- TIME-BASED PACKET PROCESSING ---
                # Simulate NFV processing delay + Network Jitter
                target_delay = PRIORITY_MAP[p_type]
                actual_processing = target_delay + random.uniform(0.001, 0.005)
                time.sleep(actual_processing) 
                
                exit_time = time.time()
                latency = (exit_time - arrival) * 1000 # Convert to ms
                jitter = abs(latency - (target_delay * 1000))

                with self.lock:
                    self.processed_count += 1
                    self.total_jitter += jitter
                
                # Console Output representing the "Network Dashboard"
                status = "PASS" if latency <= (target_delay * 1000) + 5 else "DELAY"
                print(f"| ID: {p_id[:8]} | PRIO: {p_type:6} | LATENCY: {latency:6.2f}ms | JITTER: {jitter:4.2f}ms | STATUS: {status} |")
                
                self.packet_queue.task_done()
            except queue.Empty:
                break

    def traffic_generator(self):
        """Simulates external devices sending packets into the infrastructure."""
        priorities = ["HIGH", "MEDIUM", "LOW"]
        for _ in range(TOTAL_PACKETS_TO_SIMULATE):
            p_id = str(uuid.uuid4())
            p_type = random.choice(priorities)
            self.sdn_controller_logic(p_id, p_type)
            time.sleep(random.uniform(0.02, 0.08)) # Arrival rate
        
        self.is_running = False

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    print("="*80)
    print(" TIME-BASED PACKET NETWORK SIMULATION: SDN & NFV TRANSFORMATION")
    print("="*80)
    print(f"| {'PACKET_ID':11} | {'TYPE':6} | {'LATENCY':11} | {'JITTER':10} | {'STATUS':8} |")
    print("-"*80)

    network = NextGenNetwork()

    # Start the NFV Worker (The Service Layer)
    vnf_thread = threading.Thread(target=network.nfv_service_node)
    
    # Start the Traffic Generator (The Infrastructure Layer)
    gen_thread = threading.Thread(target=network.traffic_generator)

    start_sim = time.time()
    vnf_thread.start()
    gen_thread.start()

    gen_thread.join()
    vnf_thread.join()
    end_sim = time.time()

    # Final Analytics
    avg_j = network.total_jitter / network.processed_count if network.processed_count > 0 else 0
    print("-"*80)
    print(f"SIMULATION COMPLETE in {round(end_sim - start_sim, 2)}s")
    print(f"Total Packets Processed: {network.processed_count}")
    print(f"Average Network Jitter: {round(avg_j, 3)}ms")
    print("="*80)