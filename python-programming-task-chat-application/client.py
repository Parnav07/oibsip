import socket
import threading


HOST = "127.0.0.1"
PORT = 5001


def receive_messages(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                print("\nDisconnected from server.")
                break
            print(data.decode("utf-8"), end="")
        except OSError:
            break


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        try:
            client.connect((HOST, PORT))
        except ConnectionRefusedError:
            print("Could not connect. Start server.py first.")
            return

        threading.Thread(target=receive_messages, args=(client,), daemon=True).start()
        while True:
            try:
                message = input()
            except (EOFError, KeyboardInterrupt):
                message = "/quit"
            client.sendall(message.encode("utf-8"))
            if message.lower() in {"/quit", "quit", "exit"}:
                break


if __name__ == "__main__":
    main()
