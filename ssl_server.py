import socket
import ssl
import threading

HOST = "0.0.0.0" 
PORT = 7001

clients = []  
usernames = {} 

def handle_client(conn):
    try:
        username = conn.recv(1024).decode().strip()
        if not username:
            conn.close()
            return

        clients.append(conn)
        usernames[conn] = username
        print(f"{username} connected (SSL)")

        while True:
            msg = conn.recv(4096)
            if not msg:
                break

            full_msg = f"[{username}] {msg.decode().strip()}"
            print(full_msg) 

            for c in clients:
                try:
                    c.send(full_msg.encode())
                except:
                    pass

    except Exception as e:
        print(f"[Client Error] {e}")
    finally:
        if conn in clients:
            clients.remove(conn)
        if conn in usernames:
            print(f"{usernames[conn]} disconnected")
            del usernames[conn]
        conn.close()

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile="cert.pem", keyfile="key.pem")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen()
print(f"SSL Server running on port {PORT}...")

while True:
    client_socket, addr = server.accept()
    try:
        conn = context.wrap_socket(client_socket, server_side=True, do_handshake_on_connect=True)
        threading.Thread(target=handle_client, args=(conn,), daemon=True).start()
    except Exception as e:
        print(f"[SSL Handshake Error] {e}")