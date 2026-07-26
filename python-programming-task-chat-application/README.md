# Task 5 - Chat Application

A two-user command-line chat application using Python sockets and threads.

## Features

- `server.py` listens for incoming client connections on localhost.
- `client.py` connects to the server from the same machine.
- Supports real-time message exchange between connected clients.
- Prefixes messages with timestamps.
- Notifies users when someone joins or disconnects.
- Handles `/quit`, `quit`, or `exit` as graceful disconnect commands.

## Run

Open one terminal for the server:

```bash
python server.py
```

Open two more terminals for two users:

```bash
python client.py
```

Type your name when prompted, then start chatting.

## Security Transparency

Messages are sent as plain UTF-8 text over localhost sockets. They are not encrypted and are not stored. This is suitable for a beginner networking demo, not for production messaging.
