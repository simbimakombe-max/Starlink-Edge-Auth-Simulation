import numpy as np

def simulate_starlink_efficiency():
    # --- CONSTANTS (Based on Gen2 Specs) ---
    TOTAL_BANDWIDTH_MBPS = 5.0  # Total capacity per beam (LTE/Direct-to-Cell)
    NUM_USERS = 1500            # Active users in a high-density cell
    SIGNALING_PACKET_KB = 128   # Size of a standard roaming auth handshake
    ZKP_PACKET_KB = 6           # Size of your "Zero-Knowledge" ID hash
    
    # 1. GROUND-DEPENDENT MODEL (Traditional Roaming)
    # Every user must "ping" the ground HLR for every session.
    # Total Signaling = (Packet Size * Users) / Time (overhead)
    ground_overhead = (NUM_USERS * SIGNALING_PACKET_KB) / 1024  # Convert to MB
    useful_data_ground = TOTAL_BANDWIDTH_MBPS - (ground_overhead * 0.15) # 15% duty cycle
    
    # 2. EDGE AUTHENTICATION MODEL (Your Project)
    # Authentication happens in-orbit using the DSID ledger.
    edge_overhead = (NUM_USERS * ZKP_PACKET_KB) / 1024
    useful_data_edge = TOTAL_BANDWIDTH_MBPS - (edge_overhead * 0.15)
    
    # 3. THE MATH OF RECLAMATION
    reclaimed_bandwidth = useful_data_edge - useful_data_ground
    efficiency_gain = (reclaimed_bandwidth / TOTAL_BANDWIDTH_MBPS) * 100
    
    print("--- STARLINK PROJECT SIMULATION RESULTS ---")
    print(f"Total Beam Capacity: {TOTAL_BANDWIDTH_MBPS} Mbps")
    print(f"Ground-Auth Throughput: {useful_data_ground:.2f} Mbps")
    print(f"Edge-Auth Throughput: {useful_data_edge:.2f} Mbps")
    print(f"--- RECLAIMED BANDWIDTH: {reclaimed_bandwidth:.2f} Mbps ---")
    print(f"TOTAL EFFICIENCY GAIN: {efficiency_gain:.2f}%")
    print("-------------------------------------------")

if __name__ == "__main__":
    simulate_starlink_efficiency()
