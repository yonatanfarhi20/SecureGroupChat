import socket
import threading

import matrix as m
import crypto

def receive():
    while True:
        try:
            message=client.recv(4096).decode('utf-8')
            message_dec=crypto.decrypt(message,key)
            if message_dec=='NICK':
                nickname_enc=crypto.encrypt(nickname,key)
                client.send(nickname_enc.encode('utf-8'))
            else:
                print(message_dec)
        except Exception as e:
            print(f"An error occurred! {e}")
            client.close()
            break
def write():
    while True:
        try:
            message = input()
            format_message = f'{nickname}: ' + message
            format_message_enc=crypto.encrypt(format_message,key)
            client.send(format_message_enc.encode('utf-8'))
        except Exception as e:
            print(f"Error sending message: {e}")
            client.close()
            break

key=m.Matrix(10,20,30,40)
HOST='127.0.0.1'
PORT=5555
nickname = input("Choose your nickname: ")
client=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))
threading.Thread(target=receive).start()
threading.Thread(target=write).start()