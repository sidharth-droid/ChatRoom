import threading
import socket

host_ip = "127.0.0.1"
port = 4444
name = input("Enter Name: ")

try:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((host_ip, port))
except Exception as e:
    print(f"Connection Error: {e}")
    exit()

def client_receive():
    """Receive messages from the server and handle incoming data."""
    while True:
        try:
            msg_received = client.recv(1024).decode()
            if msg_received == "Name ?":
                client.send(name.encode())
            else:
                print(msg_received)
        except Exception as e:
            print(f"Some Error Occurred while receiving: {e}")
            client.close()
            break

def client_send():
    """Send messages entered by the user to the server."""
    while True:
        try:
            msg = f'{name}: {input("")}'
            client.send(msg.encode())
        except Exception as e:
            print(f"Some Error Occurred while sending: {e}")
            client.close()
            break

thread_receiver = threading.Thread(target=client_receive)
thread_receiver.start()

thread_sender = threading.Thread(target=client_send)
thread_sender.start()
