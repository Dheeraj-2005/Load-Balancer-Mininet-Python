import socket
import threading
import time
import random

current_server_index = 0
LD_IP = "10.0.0.1"
LD_Port = 12346
s1 = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s1.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
print("Socket successfully created")
s1.bind((LD_IP, LD_Port))
s1.listen(5)
print("LD server is listening...")

servers = [
    {"ip": "10.0.0.3", "port": 12345, "weight": 2.0, "load": 0, "loss": 0},
    {"ip": "10.0.0.4", "port": 12345, "weight": 2.0, "load": 0, "loss": 0},
    {"ip": "10.0.0.5", "port": 12345, "weight": 2.0, "load": 0, "loss": 0}
    #{"ip": "10.0.0.6", "port": 12345, "weight": 2.0, "load": 0, "loss": 0}

]
server_count = len(servers)

learning_rate = 0.1

servers_lock = threading.Lock()

def select_server():
    global current_server_index
    with servers_lock:
        server=servers[current_server_index]
        current_server_index = (current_server_index + 1) % server_count
        return server

def handle_client(c, addr):
    print("Got connection from " + str(addr))
    try:
        recvmsg = c.recv(1024).decode('utf-8')

        server = select_server()
        serverIP, serverPort = server["ip"], server["port"]

        try:
            s2 = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            start_time = time.time()
            s2.connect((serverIP, serverPort))
            print("Connected to backend server: " + serverIP + ":" + str(serverPort))
            s2.send(recvmsg.encode('utf-8'))

            try:
                response = s2.recv(1024).decode('utf-8')
                end_time = time.time()
            except socket.timeout:
                server["loss"] += 1
                response = "HTTP/1.1 504 Gateway Timeout\r\n\r\n"
                end_time = start_time

            response_time = end_time - start_time
            print("Response time from server " + serverIP + ":" + str(serverPort) + ": {:.6f} seconds".format(response_time))

            c.send(response.encode('utf-8'))
            s2.close()
        except Exception as e:
            print("Error connecting to backend server " + serverIP + ":" + str(serverPort) + ": " + str(e))
            response = "HTTP/1.1 500 Internal Server Error\r\n\r\n"
            c.send(response.encode('utf-8'))
    except Exception as e:
        print("Error processing request from " + str(addr) + ": " + str(e))
    finally:
        c.close()
        print("Connection with " + str(addr) + " closed.")

def main():
    while True:
        try:
            c, addr = s1.accept()
            client_thread = threading.Thread(target=handle_client, args=(c, addr))
            client_thread.daemon = True
            client_thread.start()
        except KeyboardInterrupt:
            print("\nShutting down the server.")
            s1.close()
            break
        except Exception as e:
            print("Error accepting connections: " + str(e))

if __name__ == "__main__":
    main()
