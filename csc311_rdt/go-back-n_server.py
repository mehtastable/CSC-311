import socket
import random

def server():
	### display program title
    print("Go-Back-N Test Program - Server\n")
    
    ### initialize server
    host = "10.0.2.15"
    port = 12000
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((host, port))
    print(f"Server listening on {host}:{port}...\n")
    
    ### initialize variables
    expected_seq_num = 0
    window_size = 4
    
    while True:
        ### simulate packet loss
        rand = random.randint(0, 10)
        
        
        ### receive data from client
        data, client_address = server_socket.recvfrom(1024)
        decoded_message = data.decode()
        
        ### check for message
        if not decoded_message:
            break
        
        ### decode message
        seq_num, message = decoded_message.split(": ", 1)
        seq_num = int(seq_num)
        
        ### check for shutdown message
        if seq_num == -1:
            print("Server: Received shutdown message.")
            break
        
        ### send ACK if packets are in expected order
        if seq_num == expected_seq_num and rand > 3:
            print(f"Server: Received {message} with sequence number {seq_num}")
            ack_message = f"ACK {expected_seq_num}"
            server_socket.sendto(ack_message.encode(), client_address)
            print(f"Server: Sent ACK {seq_num}")
            expected_seq_num += 1
        
        ### timeout if packet lost
        elif rand <= 3:
        	print(f"Server: Packet {seq_num} lost...")
        
        ### resend last ACK if out of order
        else:
            print(f"Server: Out of order packet {seq_num}, expecting {expected_seq_num}")
            ack_message = f"ACK {expected_seq_num - 1}"
            server_socket.sendto(ack_message.encode(), client_address)

    print(f"Server: Server shutting down...")
    server_socket.close()

if __name__ == "__main__":
    server()
