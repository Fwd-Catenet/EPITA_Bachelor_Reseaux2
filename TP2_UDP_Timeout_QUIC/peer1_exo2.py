import sys
import select
import random
from udp_network import create_udp_socket, send_message, receive_message

UDP_IP = "127.0.0.1"
UDP_PORT = 5005

sock = create_udp_socket()
print("Peer1 UDP chat started. Type your messages:")
print("You: ", end="")

while True:
    readable, _, _ = select.select([sys.stdin, sock], [], [])

    for r in readable:
        if r == sys.stdin:
            message = sys.stdin.readline().strip()
            if not message:
                continue
            
            sn = random.randint(0, 100)
            length = len(message)
            
            formatted_msg = f"{sn}|{length}|{message}"
            send_message(sock, formatted_msg, UDP_IP, UDP_PORT)
            print(f"[Console] Envoi du SN : {sn} | Longueur : {length}")
            
            ack_data, _ = receive_message(sock)
            if ack_data.startswith("ACK|"):
                ack_num = int(ack_data.split("|")[1])
                print(f"[Console] Reçu : {ack_data}")
                if ack_num == (sn + length):
                    print("--> Resultat : ACK correct !")
                else:
                    print("--> Resultat : ACK INcorrect !")
                    
            print("\nYou: ", end="")

        elif r == sock:
            msg, addr = receive_message(sock)
            if msg and not msg.startswith("ACK|"):
                print(f"Peer2: {msg}")
                print("You: ", end="")
