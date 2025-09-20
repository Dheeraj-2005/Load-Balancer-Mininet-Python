# Prequisites

1. `python`
```
> python --version
3.5.2
```

# File Structure
```
.
|-- cache.py
|-- client.py
|-- loadbalancer_SLAB.py
|-- loadbalancer_RR.py
|-- loadbalancer_Random.py
|-- network.py
|-- server1.py
|-- server2.py
`-- server3.py
```

# Instructions
1. To create network
```
> sudo python network.py
```
2. To start all nodes
```
mininet> xterm c1, l1, d1, d2, d3
```
3. In terminal instance of d1
```
> python sever1.py
```
4. In terminal instance of d2
```
> python sever2.py
```
5. In terminal instance of d3
```
> python sever3.py
```
6. To run one of the load balancer
```
> python <filname>.py
```
7. In terminal instances of c1
```
> python client.py
```
