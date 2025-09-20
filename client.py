import socket
import threading
import time

serverIP = "10.0.0.1"
serverPort = 12346
time_gap = 0.005


total_data_received = 0
total_requests = 0
lost_requests = 0
lock = threading.Lock()
start_time = time.time()

count=0

def send_request(key):
    global total_data_received, total_requests, lost_requests,count
    try:
        s = socket.socket()
        s.connect((serverIP, serverPort))
        request = "GET /HTTP/1.1\r\nKEY:{0}\r\n\r\n".format(key)


        s.send(request.encode())


        response = s.recv(1024).decode()
        with lock:
            total_data_received += len(response)
            total_requests += 1
        count=count+1
        print("\nClient received for key {0}:\n{1}".format(key, response))
    except socket.timeout:
        with lock:
            lost_requests += 1
    except Exception as e:
        print("\nError for key {0}: {1}".format(key, str(e)))
    finally:
        s.close()


threads = []
for i in range(1, 21):
    for j in range(1, 51):
        key = str(50*(i-1) + j)
        thread = threading.Thread(target=send_request, args=(key,))
        threads.append(thread)
        thread.start()
        time.sleep(time_gap)


    time.sleep(time_gap*1000)


for thread in threads:
    thread.join()


end_time = time.time()

total_time = end_time - start_time
throughput = total_data_received / total_time

packet_loss_percentage = (lost_requests / total_requests) * 100

print(count)
print("\nThroughput: {:.2f} bytes/second".format(throughput))
print("Packet Loss: {:.2f}%".format(packet_loss_percentage))
