import socket
import threading
from datetime import datetime


HOST = "127.0.0.1"
PORT = 5001
clients = {}
lock = threading.Lock()


def timestamp():
    return datetime.now().strftime("[%H:%M]")


def broadcast(message, sender=None):
    encoded = message.encode("utf-8")
    with lock:
        disconnected = []
        for client in clients:
            if client is sender:
                continue
            try:
                client.sendall(encoded)
            except OSError:
                disconnected.append(client)
        for client in disconnected:
            clients.pop(client, None)


def handle_client(client, address):
    try:
        client.sendall("Enter your name: ".encode("utf-8"))
        name = client.recv(1024).decode("utf-8").strip() or f"{address[1]}"
        with lock:
            clients[client] = name
        join_message = f"{timestamp()} Server: {name} joined the chat.\n"
        print(join_message, end="")
        broadcast(join_message, sender=client)

        while True:
            data = client.recv(1024)
            if not data:
                break
            text = data.decode("utf-8").strip()
            if text.lower() in {"/quit", "quit", "exit"}:
                break
            message = f"{timestamp()} {name}: {text}\n"
            print(message, end="")
            broadcast(message, sender=client)
    except OSError:
        pass
    finally:
        with lock:
            name = clients.pop(client, "A user")
        client.close()
        leave_message = f"{timestamp()} Server: {name} disconnected.\n"
        print(leave_message, end="")
        broadcast(leave_message)


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()
        print(f"Chat server listening on {HOST}:{PORT}")
        while True:
            client, address = server.accept()
            threading.Thread(target=handle_client, args=(client, address), daemon=True).start()


if __name__ == "__main__":
    main()
