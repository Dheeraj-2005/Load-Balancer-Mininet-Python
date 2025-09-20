import socket
import threading
import time

time_gap = 0.5
serverIP = "10.0.0.5"
serverPort = 12345

database = {str(i): str(i) for i in range(1, 1001)}

s = socket.socket()
s.bind((serverIP, serverPort))
s.listen(5)
print("Socket is listening...")

lock = threading.Lock()


def parse_http_request(request):
    lines = request.split("\r\n")
    method = lines[0].split()[0]
    key = None
    value = None

    for line in lines[1:]:
        if line.startswith("KEY:"):
            key = line.split(":")[1].strip()
        if line.startswith("VALUE:"):
            value = line.split(":")[1].strip()
    return method, key, value


def handle_client(client_socket, client_address):
    global database
    try:
        recvmsg = client_socket.recv(1024).decode()

        method, key, value = parse_http_request(recvmsg)

        if method == "GET":
            if key in database:
                response = "HTTP/1.1 200 OK\r\nKEY:{} VALUE:{}\r\n\r\n".format(key, database[key])
            else:
                response = "HTTP/1.1 404 Not Found\r\n\r\n"
        elif method == "PUT":
            if key and value:
                database[key] = value
                response = "HTTP/1.1 200 OK\r\nAdded KEY:{}\r\n\r\n".format(key)
            else:
                response = "HTTP/1.1 400 Bad Request\r\n\r\n"
        elif method == "DELETE":
            if key in database:
                del database[key]
                response = "HTTP/1.1 200 OK\r\nDeleted KEY:{}\r\n\r\n".format(key)
            else:
                response = "HTTP/1.1 404 Not Found\r\n\r\n"
        else:
            response = "HTTP/1.1 400 Bad Request\r\n\r\n"

        time.sleep(time_gap)

        client_socket.send(response.encode())
    except Exception as e:
        print("Error handling client from {}: {}".format(client_address, e))
    finally:
        client_socket.close()


def client_thread(client_socket, client_address):
    with lock:
        #print("Lock Taken")
        handle_client(client_socket, client_address)
        #print("Lock Released")


client_count = 0
while True:
    client_socket, client_address = s.accept()
    client_count += 1
    print("Client {} connected from {}".format(client_count, client_address))

    thread = threading.Thread(target=client_thread, args=(client_socket, client_address))
    thread.start()
