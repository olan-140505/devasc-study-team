import socket

def connect_ssh(host, port):
    # BUG: port salah, seharusnya 22
    s = socket.socket()
    s.connect((host, 2222))
    return s
