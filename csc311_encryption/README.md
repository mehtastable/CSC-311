# Compression Program
Jeremy Quijano

CSC 311 - Fall 2024

## Sending Encrypted Files
The purpose of this program is to use socket programming to send an encrypted file from a client to a server. I used DES protocol and python socket programming for this project.

## Server Program: encryption_server.py
The server program creates the server, allows a client to connect to it, and enables send/receive procedures to take place.

Program functions:

1. Initialize server
    - Host = 10.0.2.15
        - VirtualBox IP Address
    - Port = 12000
        - Arbitrary port number
2. Create server
    - Set to listen for connections
3. Connect to client if requested
4. Receive data from client
    - Receive in chunks if necessary
        - This step caused a lot of issues for me!
5. Time how long the transfer takes and display it
6. Decrypt data and save it
    - Use the "pre-shared" key and iv
        - I wasn't able to work out how to create a key and send it.
        - Just set both the same in the code
7. 7. Close socket when finished

## Client Program: encryption_client.py
The client program encrypts a text file, connects to a server, and sends it to the server.

Program functions:

1. Open text file to be encrypted and sent
2. Encrypt file using DES
    - Use "pre-shared" key and iv
    - Set both the same in the code
3. Connect to server
4. Send data to the server
    - Sendall will send in chunks if necessary
5. Time how long the transfer takes and display it
6. Close socket when finished
