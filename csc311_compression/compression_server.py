import socket
import time

### receive file function
def receive_file(connection, filename):
    with open(filename, 'wb') as f:
        while True:
            data = connection.recv(1024)
            if not data:
                break
            f.write(data)

### main server program
def server_program():
	### initizlize server
    host = '10.0.2.15'
    port = 12000
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(1)
    print(f"Server listening on {host}:{port}...")
    
    ### connect to client
    client_connection, client_address = server_socket.accept()
    print(f"Connection from {client_address} established.")
	
	### receive file and time
    start_time = time.time()
    receive_file(client_connection, 'compressed_text')
    end_time = time.time()

	### print elapsed time
    print(f"Compressed file received in {end_time - start_time:.4f} seconds.")
    
    ### close connection when finished
    client_connection.close()

### initialize program
if __name__ == "__main__":
    server_program()

