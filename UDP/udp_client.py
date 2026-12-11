
import socket
import struct

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.settimeout(5)

server_address = ("127.0.0.1", 5001)

filename = input("Enter filename: ")

client.sendto(filename.encode(), server_address)

response, _ = client.recvfrom(1024)

if response == b"ERR":
    print("File not found on server.")

else:
    status, total_chunks, filesize = response.decode().split("|")

    total_chunks = int(total_chunks)
    filesize = int(filesize)

    data = bytearray()

    for i in range(total_chunks):

        while True:
            try:
                packet, addr = client.recvfrom(2048)

                if addr != server_address or len(packet) < 4:
                    continue

                seq = struct.unpack("!I", packet[:4])[0]

                if seq == i:
                    data.extend(packet[4:])
                    client.sendto(struct.pack("!I", i), server_address)
                    break

            except socket.timeout:
                print("Waiting for packet", i)

    data = data[:filesize]

    output_name = "received_" + filename.split("/")[-1]

    with open(output_name, "wb") as f:
        f.write(data)

    print("File received successfully!")
    print("Contents:\n", data.decode(errors="replace"))

client.close()
