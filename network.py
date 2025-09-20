from mininet.net import Mininet
# from mininet.node import RemoteController
from mininet.cli import CLI
from mininet.log import setLogLevel

def myNetwork():
    net = Mininet()

    print("*** Adding switches")
    s1 = net.addSwitch('s1')

    print("*** Adding hosts")
    hosts = []


    l1 = net.addHost('l1')
    c1 = net.addHost('c1')
    d1 = net.addHost('d1')
    d2 = net.addHost('d2')
    d3 = net.addHost('d3')
    # d4 = net.addHost('d4')

    hosts.append(l1)
    hosts.append(c1)
    hosts.append(d1)
    hosts.append(d2)
    hosts.append(d3)
    # hosts.append(d4

    net.addLink(l1, s1)
    net.addLink(c1, s1)
    net.addLink(d1, s1)
    net.addLink(d2, s1)
    net.addLink(d3, s1)
    # net.addLink(d4, s1)


    print("*** Adding local controller")
    net.addController('c0')

    print("*** Starting network")
    net.start()

    for host in hosts + [l1]:
        ip = host.IP()  # Get IP address of the host
        for intf in host.intfList():  # Iterate over the interfaces of the host
            port = intf.name  # Get the port name of the interface (e.g., h1-eth0)
            print('{}: IP={}, Port={}'.format(host.name, ip, port))

    print("*** Running CLI")
    CLI(net)

    print("*** Stopping network")
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    myNetwork()
