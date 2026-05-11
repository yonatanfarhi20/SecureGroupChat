import socket
import threading

import matrix as m
import crypto

def remove(client):
    nickname = None
    with clients_lock:
        if client in clients:
            index=clients.index(client)
            clients.remove(client)
            client.close()
            nickname=nicknames[index]
            nicknames.remove(nickname)
    if nickname:
        broadcast(f'{nickname} left the chat!'.encode('utf-8'), None)
def broadcast(message,sender_client):
    with clients_lock:
        for client in clients:
            if client!=sender_client:
                try:
                    client.send(message)
                except Exception as e:
                    print(f"Connection error: {e}")
                    remove(client)
def handle(client):
    while True:
        try:
            message=client.recv(4096)
            broadcast(message,client)
        except Exception as e:
            print(f"User disconnected: {e}")
            remove(client)
            break
def receive():
    while True:
        client,address=server.accept()
        print(f"Connected with {str(address)}")
        client.send(crypto.encrypt('NICK',key).encode('utf-8'))
        nickname=client.recv(4096).decode('utf-8')
        nickname_dec=crypto.decrypt(nickname,key)
        with clients_lock:
            nicknames.append(nickname_dec)
            clients.append(client)
        print(f"Nickname is {nickname_dec}")
        broadcast(crypto.encrypt(f"{nickname_dec} joined the chat!",key).encode('utf-8'),client)
        client.send(crypto.encrypt('Connected to the server!',key).encode('utf-8'))
        thread=threading.Thread(target=handle,args=(client,))
        thread.start()

key=m.Matrix(10,20,30,40)
HOST='127.0.0.1'
PORT=5555
clients = []
nicknames = []
clients_lock = threading.RLock()
server=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST,PORT))
server.listen()
print(f"Server is listening on {HOST}:{PORT}...")
receive()
