import socket

def connect_ssh(host, port):
    # fixed: port SSH standar
    s = socket.socket()
    s.connect((host, 22))
    return s
