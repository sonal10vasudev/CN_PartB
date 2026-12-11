
def crc_ccitt(data):
    crc = 0xFFFF

    for byte in data:
        crc ^= byte << 8

        for _ in range(8):
            if crc & 0x8000:
                crc = (crc << 1) ^ 0x1021
            else:
                crc = crc << 1

            crc &= 0xFFFF

    return crc


data = input("Enter data: ")

crc = crc_ccitt(data.encode())

print("CRC value:", format(crc, "04X"))

transmitted = data.encode() + crc.to_bytes(2, "big")

print("Transmitted data:", transmitted.hex().upper())

received = input("\nEnter received data in hexadecimal: ")

try:
    received_bytes = bytes.fromhex(received)

    if crc_ccitt(received_bytes) == 0:
        print("No error detected.")
    else:
        print("Error detected!")

except ValueError:
    print("Invalid hexadecimal input.")
