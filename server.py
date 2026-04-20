# Name: Jaleel Swain
# Project: Multi-Threaded Echo Server

import socket
import threading

HOST = '127.0.0.1'   # Localhost
PORT = 5000          # Port number

# Function to handle each client
def handle_client(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected.")

    while True:
        try:
            message = conn.recv(1024).decode()
            if not message:
                break

            print(f"[{addr}] {message}")

            # Echo message back
            conn.send(message.encode())

        except:
            break

    print(f"[DISCONNECTED] {addr} disconnected.")
    conn.close()


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"[LISTENING] Server is running on {HOST}:{PORT}")

    while True:
        conn, addr = server.accept()

        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

        print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")


start_server()