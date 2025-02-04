# Compression Program
Jeremy Quijano

CSC 311 - Fall 2024

## Server/Client Compression
The purpose of this program is to use socket programming to send a compressed file from a client to a server. 
I time the operation to compare the elapsed time required to send the original file and the compressed file.
I followed similarly to our previous socket programs and methods.

## Program Functions
I was not able to adequately automate the process for choosing a file, and sending more than one file at a time.
To change the file, you must edit the original_file variable in the compression_client.py file. 
You will also have to comment/uncomment the send_file function for original or compressed.
The server side will save the file as compressed_text. You can edit this manually to change the name.

There are many automations that I wanted to include, however, I ran out of time.

## Server Program: compression_server.py
1. Initialize the server
    1. Host is the VirtualBox Router with ip: 10.0.2.15
    2. Port is arbitrary: 12000

2. Create socket, and bind it using our host and ip
    1. Print that server is ready and listening

3. Wait for client to make connection

4. Accept and receive file sent from client
    1. Time to compare between original/compressed files

5. Print
    1. File received
    2. Time elapsed

6. Close socket when finished

## Client Program: compression_client.py
1. Initialize the client
    1. Host is the VirtualBox Router with ip: 10.0.2.15
    2. Port is arbitrary: 12000

2. Create socket, and connect it using our host and ip

3. Compress file
    1. Using gzip for text
    2. Using PIL for images

4. Output size of original and compressed files

5. Send file to server
    1. Time to compare between original/compressed files

6. Print
    1. Which file being sent (original or compressed)
    2. Elapsed time

7. Close socket when finished