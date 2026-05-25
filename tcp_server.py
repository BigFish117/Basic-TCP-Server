#!/usr/bin/env python3
import socket
import threading

#0.0.0.0 means listen to all available interfaces
bind_ip = '0.0.0.0'
bind_port = 9998

def handle_client(client_socket):
    """
    This function runs in a seperate thread for each client.
    It handles the conversation with the connected system.
    """
    #using 'with' auto closes socket when done
    with client_socket as sock:

        #receive data from client (buffer size 1024)
        request = sock.recv(1024)

        print(f'[*] Received: {request.decode("utf-8")}')

        # Send a packet back to client
        sock.send(b'ACK')

def main():
    #1 create socket object
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    #2 bind to Ip and port
    server.bind((bind_ip, bind_port))

    #3 start listening (max backlog 5 connections)
    server.listen(5)

    print(f'[*] Listening on {bind_ip}:{bind_port}')

    #4 main loop
    while True:
        #accept () blocks until connection arrives
        client, address = server.accept()

        print(f'[*] Accepted connection from {address[0]}:{address[1]}')

        #5 spin up thread to handle client
        #allows server to go back to top of loop
        #listens for new connections immediately
        client_handler = threading.Thread(target=handle_client, args=(client,))
        client_handler.start()

if __name__ == '__main__':
    main()




