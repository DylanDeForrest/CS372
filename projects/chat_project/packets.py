import json

def send_packet(s, packet):
    data = json.dumps(packet).encode()
    length = len(data).to_bytes(2, "big")
    s.sendall(length + data)


def get_next_packet(buffer):
    if len(buffer) < 2:
        return None, buffer

    length = int.from_bytes(buffer[:2], "big")

    if len(buffer) < length + 2:
        return None, buffer

    packet = json.loads(buffer[2:length + 2].decode())
    buffer = buffer[length + 2:]

    return packet, buffer