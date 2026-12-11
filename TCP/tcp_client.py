
import socket
import struct

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("127.0.0.1", 5000))

filename = input("Enter filename: ")

client.sendall((filename + "\n").encode())

header = b""

while len(header) < 9:
    part = client.recv(9 - len(header))
    if not part:
        raise ConnectionError("Server disconnected")
    header += part

status = header[0]
size = struct.unpack("!Q", header[1:])[0]

if status == 1:
    data = b""

    while len(data) < size:
        part = client.recv(min(4096, size - len(data)))
        if not part:
            raise ConnectionError("Incomplete file received")
        data += part

    with open("received_" + filename.split("/")[-1], "wb") as f:
        f.write(data)

    print("File received successfully!")
    print("Contents:\n", data.decode(errors="replace"))

else:
    print("File not found on server.")

client.close()
