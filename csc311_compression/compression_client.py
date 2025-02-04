### import packages
import socket
import time
import gzip
import os
from PIL import Image

### compress text function
def compress_text(file_path):
    ### compress text using gzip
    compressed_text_path = f"{file_path}.gz"
    with open(file_path, 'rb') as f_input:
        with gzip.open(compressed_text_path, 'wb') as f_output:
            f_output.writelines(f_input)
    return compressed_text_path

### compress image function
def compress_image(original_image_path, compressed_image_path):
    compressed_image_path = f"{original_image_path}_compressed.jpeg"
    
    img = Image.open(original_image_path)
    
    ### can adjust quality for more/less compression
    img.save(compressed_image_path, format="JPEG", quality=85)
    
    return compressed_image_path

### send file function
def send_file(file_path):
    host = "10.0.2.15"
    port = 12000
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((host, port))
    
    ### send file and time process
    start_time = time.time()
    with open(file_path, 'rb') as f:
        while (data := f.read(1024)):
            client_socket.send(data)
    end_time = time.time()

	### print elapsed time
    print(f"File {file_path} sent in {end_time - start_time:.4f} seconds.")
    
    ### close connection when finished
    client_socket.close()

def client_program():
	### set file path
    original_file = 'MobyDick.txt'
    
    ### compress text
    print("Compressing text using gzip")
    compressed_file = compress_text(original_file)
    
    ### compress image
    #print("Compressing image using PIL")
    #compressed_file = compress_image(original_file)
    
    ### print size of original and compressed file
    original_size = os.path.getsize(original_file)
    compressed_size = os.path.getsize(compressed_file)
    print(f"Original file size: {original_size} bytes")
    print(f"Compressed file size: {compressed_size} bytes")
    
    ### send original file
    #print("Sending original file ... ")
    #send_file(original_file)
    
    ### send compressed file
    print("Sending compressed file ... ")
    send_file(compressed_file)

### initialize program
if __name__ == "__main__":
    client_program()

