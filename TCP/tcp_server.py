
import socket
import struct
import os

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("127.0.0.1", 5000))
server.listen(1)

print("TCP Server waiting for client...")

conn, addr = server.accept()
print("Connected to:", addr)

try:
    file = conn.makefile("rb")
    filename = file.readline().decode().strip()

    if os.path.isfile(filename):
        with open(filename, "rb") as f:
            data = f.read()

        conn.sendall(b"\x01" + struct.pack("!Q", len(data)))
        conn.sendall(data)

        print("File sent successfully.")

    else:
        conn.sendall(b"\x00" + struct.pack("!Q", 0))
        print("File not found.")

finally:
    conn.close()
    server.close()
