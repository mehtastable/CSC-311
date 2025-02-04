import socket
import random
import time

def server():
	### display program title
	print(f"Stop-And-Wait Test Program - Server\n")
	
	### initizlize server
	host = '10.0.2.15'
	port = 12000
	server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
	server_socket.bind((host, port))
	server_socket.listen(1)
	print(f"Server listening on {host}:{port}...\n")
    
	### connect to client
	client_connection, client_address = server_socket.accept()
	print(f"Server: Connection from {client_address} established...\n")

	### set variable to compare sequence numbers
	expected_seq_num = 0
	while True:
		### generate random number in range 0 to 10
		rand = random.randint(0, 10)
		
		### receive data from client
		data = client_connection.recv(1024)
		seq_num, message = data.decode().split(": ", 1)
		seq_num = int(seq_num)
		
		### check for shut down message
		if seq_num == -1:
			print(f"Server: Received shutdown message...")
			break
			
		### check if received packet is expected packet
		if seq_num == expected_seq_num and rand > 3:
			print(f"Server: Received{message} with sequence number {seq_num}")
			ack_message = f"ACK {seq_num}"
			print(f"Server: Sending {ack_message}")
			client_connection.send(ack_message.encode())
			expected_seq_num += 1
		
		### print packet lost
		else:
			print(f"Server: Packet {expected_seq_num} lost...")
	
	
	client_connection.close()
	server_socket.close()

### initiate program
if __name__ == "__main__":
    server()
