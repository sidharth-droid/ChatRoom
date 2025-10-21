import socket
import threading
host_IP = "127.0.0.1"
port = 4444

serverObj = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
serverObj.bind((host_IP,port))
serverObj.listen()

clients_list = []
clients_name = []

def broadcast_message(msg):
    """
    Sends a message to all connected clients in the chat room.
    Iterates through the global clients_list and transmits the given message to each client.
    """
    for client in clients_list:
        client.send(msg)

def client_handler(client):
    """
    Handles communication with a single client.
    Continuously listens for incoming messages from the client and broadcasts them.
    If an error occurs (e.g., client disconnects), it removes the client from the list,
    closes the connection, and notifies others in the chat room.
    """
    while True:
        try:
            msg = client.recv(1024)
            broadcast_message(msg)
        except:
            client_index = clients_list.index(client)
            client_name = clients_name[client_index]
            clients_list.remove(client)
            client.close()
            broadcast_message(f'{client_name} has left the chat room'.encode())
            clients_name.remove(client_name)
            break
def receive_connections():
    """
    Accepts incoming client connections and sets up their participation in the chat room.
    Prompts each client for a name, adds them to the tracking lists, and starts a new thread 
    to handle their communication independently.
    """
    while(True):
        print("Server Running...")
        client,addr = serverObj.accept()
        print(f"Connection established with client {str(addr)}")
        client.send("Name ?".encode())
        client_name = client.recv(1024).decode()
        clients_name.append(client_name)
        clients_list.append(client)
        print(f"Client Name is {client_name}")
        broadcast_message(f"{client_name} is connected to chat room".encode())
        client.send("\nYou Are connected to the room ".encode())
        thread = threading.Thread(target=client_handler,args=(client,))
        thread.start()

receive_connections()


