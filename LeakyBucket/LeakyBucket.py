
capacity = int(input("Enter bucket capacity: "))
output_rate = int(input("Enter output rate: "))
n = int(input("Enter number of time intervals: "))

bucket = 0

for i in range(n):
    incoming = int(input(f"\nEnter packets arriving at interval {i + 1}: "))

    print("Incoming packets:", incoming)

    if bucket + incoming > capacity:
        dropped = bucket + incoming - capacity
        bucket = capacity
    else:
        dropped = 0
        bucket += incoming

    print("Packets dropped:", dropped)

    sent = min(bucket, output_rate)
    bucket -= sent

    print("Packets sent:", sent)
    print("Packets remaining:", bucket)

print("\nPackets left in bucket:", bucket)
