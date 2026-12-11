
import socket
import os
import struct

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(("127.0.0.1", 5001))

print("UDP Server waiting for client...")

while True:
    request, addr = server.recvfrom(1024)
    filename = request.decode().strip()

    print("Requested file:", filename)

    if not os.path.isfile(filename):
        server.sendto(b"ERR", addr)
        continue

    with open(filename, "rb") as f:
        data = f.read()

    chunk_size = 1024
    chunks = [
        data[i:i + chunk_size]
        for i in range(0, len(data), chunk_size)
    ]

    server.sendto(
        f"OK|{len(chunks)}|{len(data)}".encode(), addr
    )

    for i, chunk in enumerate(chunks):
        packet = struct.pack("!I", i) + chunk

        while True:
            server.sendto(packet, addr)
            server.settimeout(2)

            try:
                ack, client_addr = server.recvfrom(1024)

                if client_addr == addr and ack == struct.pack("!I", i):
                    break

            except socket.timeout:
                print("Resending packet", i)

    print("File sent successfully.")
