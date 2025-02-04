import socket
import random

def server():
	### display program title
    print("Selective Repeat Test Program - Server\n")
    
    ### initialize server
    host = "10.0.2.15"
    port = 12000
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((host, port))
    print(f"Server listening on {host}:{port}...\n")
    
    ### initialize variables
    window_size = 4
    expected_seq_num = 0
    buffer = {}

    while True:
        ### simulate packet loss
        rand = random.randint(0, 10) 
        
        ### receive data from client
        data, client_address = server_socket.recvfrom(1024)
        decoded_message = data.decode()
        
        ### check for valid data
        if not decoded_message:
            break
        
        ### decode message
        seq_num, message = decoded_message.split(": ", 1)
        seq_num = int(seq_num)
        
        ### check for shutdown message
        if seq_num == -1:
            print("Server: Received shutdown message.")
            break
        
        ### ACK if received expected packet and packet not lost
        if seq_num == expected_seq_num and rand > 3:
            print(f"Server: Received {message} with sequence number {seq_num}")
            ack_message = f"ACK {seq_num}"
            server_socket.sendto(ack_message.encode(), client_address)
            expected_seq_num += 1
            
            ### send packets in buffer
            while expected_seq_num in buffer:
                print(f"Server: Delivering buffered packet {expected_seq_num}")
                del buffer[expected_seq_num]
                ack_message = f"ACK {expected_seq_num}"
                server_socket.sendto(ack_message.encode(), client_address)
                expected_seq_num += 1
        else:
            ### buffer packets if out of order
            print(f"Server: Out of order packet {seq_num}, expected {expected_seq_num}")
            buffer[seq_num] = message
            ack_message = f"ACK {expected_seq_num - 1}"
            server_socket.sendto(ack_message.encode(), client_address)

	### shutdown server
    print(f"Server: Server shutting down...")
    server_socket.close()

### initiate program
if __name__ == "__main__":
    server()
