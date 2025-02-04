import socket
import time

def client():
	### display program title
	print(f"Stop-And-Wait Test Program - Client\n")
	
	### vitualbox ip address
	host = "10.0.2.15"
	port = 12000
	
	### create client socket
	client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
	client_socket.connect((host, port))
	print(f"Client: Connected to {host}:{port}...\n")
    
	### timeout for ACK message
	client_socket.settimeout(2)
    
	### set number of test packets to send
	total_packets = 10
    
	### send packets to server
	for seq_num in range(total_packets):
		timer_start = time.time()
		message = f"{seq_num}: Packet {seq_num}"
		client_socket.send(message.encode())
		print(f"Client: Sent {message}")

		### loop until ack sent
		while True:
			### print ack and continue to send
			try:
				ack = client_socket.recv(1024)
				ack, ack_num = ack.decode().split(" ", 1)
				ack_num = int(ack_num)
				timer = time.time() - timer_start
				print(f"Client: Received ACK {ack_num}")
				print(f"Client: Time elapsed: {timer:.5f} seconds")
				break
			
			### resend if timeout
			except socket.timeout:
				timer_start = time.time()
				print(f"Client: Timeout, resending {seq_num}")
				client_socket.send(message.encode())
    
    ### send shut down message to server
	message = f"{-1}: Shut Down"
	client_socket.send(message.encode())
    
	print(f"Client: No more messages to send...")
	client_socket.close()

### initiate program
if __name__ == "__main__":
    client()
