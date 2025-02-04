import os
import socket
import time
import shutil
from PIL import Image
import gzip


def compress_file(input_file: str, output_file: str, is_image: bool = False):
    """Compress a file (text or image)."""
    if is_image:
        # For image compression, we'll save the image as PNG (lossless compression)
        image = Image.open(input_file)
        image.save(output_file, format='PNG')
    else:
        # For text files, use gzip compression
        with open(input_file, 'rb') as f_in:
            with gzip.open(output_file, 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)


def prompt_for_files():
    """Prompt the user to input file paths for sending."""
    files = []
    while True:
        file_path = input("Enter the path of the file to send (or type 'done' to finish): ")
        if file_path.lower() == 'done':
            break
        if os.path.exists(file_path):
            files.append(file_path)
        else:
            print(f"Error: The file '{file_path}' does not exist. Please enter a valid file path.")
    return files


def send_file(client_socket, file_path, is_image=False):
    """Send a file to the server."""
    # Send the file name and size first
    file_size = os.path.getsize(file_path)
    file_name = os.path.basename(file_path)
    
    # Send filename and file size
    client_socket.sendall(f"{file_name} {file_size} {is_image}\n".encode())

    # Open the file and send it in chunks
    with open(file_path, 'rb') as f:
        while chunk := f.read(1024):
            client_socket.sendall(chunk)


def client_program(host, port, files, is_image=False):
    """Client program to send the compressed file to the server."""
    start_time = time.time()
    # Create a socket connection to the server
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((host, port))
        for file in files:
            # Compress each file before sending
            compressed_file = f"{file}.gz"
            compress_file(file, compressed_file, is_image)
            print(f"Original file size: {os.path.getsize(file)} bytes.")
            print(f"Compressed file size: {os.path.getsize(compressed_file)} bytes.")
            send_file(client_socket, compressed_file, is_image)
    
    end_time = time.time()
    transmission_time = end_time - start_time
    print(f"Sent {len(files)} file(s). Total transmission time: {transmission_time:.2f} seconds.")


def receive_file(server_socket):
    """Receive a file from the client."""
    # Receive the filename and file size from the client
    header = server_socket.recv(1024).decode()
    file_name, file_size, is_image = header.split()
    file_size = int(file_size)
    is_image = bool(int(is_image))

    # Create a file to save the received data
    received_file_path = f"received_{file_name}"
    with open(received_file_path, 'wb') as f_out:
        remaining_size = file_size
        while remaining_size > 0:
            chunk = server_socket.recv(min(1024, remaining_size))
            if not chunk:
                break
            f_out.write(chunk)
            remaining_size -= len(chunk)
    
    return received_file_path, is_image


def server_program(host, port):
    """Server program to receive the file from the client."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((host, port))
        server_socket.listen(1)
        print(f"Server listening on {host}:{port}")
        
        conn, addr = server_socket.accept()
        print(f"Connection from {addr} has been established.")

        start_time = time.time()
        file_path, is_image = receive_file(conn)
        end_time = time.time()
        
        transmission_time = end_time - start_time
        print(f"Received file {file_path}. Transmission time: {transmission_time:.2f} seconds.")
        
        return file_path, is_image


def main():
    host = "127.0.0.1"  # Use localhost for testing or an actual IP for virtual network
    port = 65432
    
    # Prompt the user for files to send
    files = prompt_for_files()
    
    # Determine if files are images (simple check for .jpg, .jpeg, .png, etc.)
    is_image = False
    if files:
        file_extension = files[0].split('.')[-1].lower()
        is_image = file_extension in ['jpg', 'jpeg', 'png', 'bmp', 'gif']
    
    # Start the server in a separate process or thread
    import threading
    server_thread = threading.Thread(target=server_program, args=(host, port))
    server_thread.start()

    # Start the client
    client_program(host, port, files, is_image)
    
    server_thread.join()


if __name__ == "__main__":
    main()

