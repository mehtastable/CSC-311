import socket
from Crypto.Cipher import DES
from Crypto.Util.Padding import unpad
import time

### pre-shared key (same key for server and client)
key = b'abcdefgh'

### decryption function
def decrypt_data(encrypted_data):
    ### create DES cipher object using CBC modes
    cipher = DES.new(key, DES.MODE_CBC, iv=b'12345678')
    
    ### DES requires blocks of 8 bytes
    ### use unpad to ensure block sizes of original data remain the same
    decrypted_data = unpad(cipher.decrypt(encrypted_data), DES.block_size)
    
    ### return decrypted data
    return decrypted_data

### client connection function
def client_connection(client_socket):
	### time encrypted data transfer
	transfer_start = time.time()
	
	### inform user of incoming data
	print("Server: Receiving encrypted file...")
    
    ### receive data from client
	encrypted_data = b""
    
    ### receive in chunks if necessary
	while True:
		chunk = client_socket.recv(1024)
        
        ### if chunk not necessary, break
		if not chunk:
			break
        
        ### continue adding chunks together until all data sent
		encrypted_data += chunk
    
    ### time encrypted data transfer
	transfer_time = time.time() - transfer_start
	print(f"Server: Encrypted data transfer time: {transfer_time:.5f} seconds")
    
    ### decrypt data
	decrypted_data = decrypt_data(encrypted_data)
    
    ### save decrypted data
	with open("decrypted_file.txt", "wb") as file:
		file.write(decrypted_data)
    
    ### file decrypted and saved
	print("Server: Decrypted file saved as 'decrypted_file.txt'.")
	client_socket.close()

def server_start():
    ### server host and port
    host = "10.0.2.15"
    port = 12000
    
    ### initiate server
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(1)
    print(f"Server is listening on {host}:{port}...")
    
    ### connect to client
    client_socket, client_address = server_socket.accept()
    print(f"Server: Connection established with {client_address}")
    
    ### receive data from client
    client_connection(client_socket)
    
    server_socket.close()

if __name__ == "__main__":
    server_start()
