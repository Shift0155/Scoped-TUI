import ifaddr, socket, asyncio
# List all of the IPs ╔╗╚╝╠╣║═╟─╢
print(f"╔═{'IP ADDRESSES':═^64}═╗")
for adapter in ifaddr.get_adapters():
    print(f"╟─{adapter.nice_name:─^64}─╢")
    storedIps: list = []
    for ip in adapter.ips:
        if ip.is_IPv6: storedIps.append(ip.ip[0])
        else:          storedIps.append(ip.ip)
    for ip in storedIps:
        print(f"║ {ip: <64} ║")
print(f"╚═{'═':═^64}═╝")

# Let user decide which IP & port to use, and try to bind it
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    while True:
        target = input("=> Enter IP:PORT (e.g. 192.168.0.1:53200, localhost:53200, :53200)\n>").split(':')
        if len(target) !=2:
            print("ERROR_INVALID_BIND/TARGET_LEN")
            continue
        try:
            target[1] = int(target[1])
        except ValueError:
            print("ERROR_INVALID_BIND/NaN")
            continue
        try:
            sock.bind(tuple(target))
        except socket.gaierror:
            print("ERROR_GAIERROR")
            continue
        except OverflowError:
            print("ERROR_INNACCESSABLE_PORT")
            continue
        except OSError:
            print("ERROR_CANNOT_BIND")
            continue
        except Exception as e:
            print(f"ERROR_INVALID_BIND/UNKNOWN_EXCEPITON\n{e}")
            continue
        break
    sock.listen()
    conn, addr = sock.accept()
    with conn:
        print(f"CONNECTION_SUCCESSFUL ({addr})")
        while conn:
            data = conn.recv(1024)
            if not data: break
            conn.sendall(data)

# async tasks
async def asyncSocketListen(): ...
async def asyncSocketSender(): ...