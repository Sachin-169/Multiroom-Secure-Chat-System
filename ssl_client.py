import socket
import ssl
import threading

HOST = input("Enter SSL server IP: ")
PORT = 7001

plain_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
plain_sock.settimeout(5)
plain_sock.connect((HOST, PORT))

context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
context.check_hostname = False
context.verify_mode = ssl.CERT_NONE
client = context.wrap_socket(plain_sock, server_hostname=HOST)

username = input("Enter username: ")
client.send((username + "\n").encode())

def receive():
    while True:
        try:
            msg = client.recv(4096)
            if not msg:
                break
            print(msg.decode(), end="\n")
        except:
            break

def send():
    while True:
        msg = input()
        try:
            client.send((msg + "\n").encode())
        except:
            break

threading.Thread(target=receive, daemon=True).start()
threading.Thread(target=send, daemon=True).start()

import time
while True:
    time.sleep(1)