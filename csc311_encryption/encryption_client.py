import socket
from Crypto.Cipher import DES
from Crypto.Util.Padding import pad
import time

### pre-shared key (same key for server and client)
key = b'abcdefgh'

def encrypt_data(data):
    ### create DES cipher object using CBC mode
    cipher = DES.new(key, DES.MODE_CBC, iv=b'12345678')
    
    ### DES requires blocks of 8 bytes
    ### use padding to ensure block sizes
    encrypted_data = cipher.encrypt(pad(data, DES.block_size)) 
    
    ### return the encrypted data
    return encrypted_data

### send encrypted file function
def send_encrypted_file(file_path, server_host, server_port):
	### open and read file
    with open(file_path, "rb") as file:
        file_data = file.read()

    ### encrypte file using DES
    encrypted_data = encrypt_data(file_data)

    ### connect to server
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((server_host, server_port))
    
    ### time encrypted data transfer
    transfer_start = time.time()
    
    ### send encrypted data to server
    print("Client: Sending encrypted file...")
    
    ### sendall, can be chunked if needed
    client_socket.sendall(encrypted_data)
    
    ### time encrypted data transfer
    transfer_time = time.time() - transfer_start
    
    ### close socket
    client_socket.close()
    
    ### prompt user of file transfer ending
    print("Client: Encrypted file sent.")
    print(f"Client: Encrypted data transfer time: {transfer_time:.5f}")

### main function
def client_start():
	### server host and port
    server_host = "10.0.2.15"
    server_port = 12000
    
    ### file to be encrypted and sent
    file_path = "MobyDick.txt"
    
    ### call send encryption function
    send_encrypted_file(file_path, server_host, server_port)

if __name__ == "__main__":
    client_start()
