import socket
import time

def client():
	### display program title
    print("Selective Repeat Test Program - Client\n")
    
    ### virtual box ip address
    host = "10.0.2.15"
    port = 12000
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    ### timeout for ACK message
    client_socket.settimeout(2)
    
    ### initialize variables
    total_packets = 10
    window_size = 4
    base = 0
    next_seq_num = 0
    buffer = {}

	### send all packets
    while base < total_packets:
        
        ### send packets in window
        while next_seq_num < base + window_size and next_seq_num < total_packets:
            timer_start = time.time()
            message = f"{next_seq_num}: Packet {next_seq_num}"
            client_socket.sendto(message.encode(), (host, port))
            print(f"Client: Sent {message}")
            buffer[next_seq_num] = message
            next_seq_num += 1
        
        ### wait for ACK
        try:
            ack, server_address = client_socket.recvfrom(1024)
            ack_message = ack.decode().split(" ")
            ack_num = int(ack_message[1])
            timer = time.time() - timer_start
            print(f"Client: Received ACK {ack_num}")
            print(f"Client: Time elapsed: {timer:.5f} seconds")
            
            ### slide window
            if ack_num >= base:
                base = ack_num + 1

		### timeout
        except socket.timeout:
            print(f"Client: Timeout, resending packets from {base}")
            timer_start = time.time()
            ### resend unacked messages
            for seq in range(base, next_seq_num):
                print(f"Client: Resending {buffer[seq]}")
                client_socket.sendto(buffer[seq].encode(), (host, port))

    ### send server shutdown message
    message = f"{-1}: Shut Down"
    client_socket.sendto(message.encode(), (host, port))
    print(f"Client: No more messages to send...")

	### close socket
    client_socket.close()

### initiate program
if __name__ == "__main__":
    client()
