import ifaddr, socket

print("=> Avaible IP addresses")
for adapter in ifaddr.get_adapters():
    for ip in adapter.ips:
        if not ip.is_IPv4:
            continue
        else:
            print(f"{adapter.nice_name} -> {ip.nice_name}: {ip.ip}")

print('')

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    while True:
        target = input("=> Enter IP & Port (e.g. 192.168.0.2:53200, localhost:53200, :53200)\n>").split(':')
        if len(target) !=2:
            print("ERROR_INVALID_IP/1")
            continue
        try:
            target[1] = int(target[1])
        except ValueError:
            print("ERROR_INVALID_IP/2")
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
            print(f"ERROR_INVALID_IP/3\n{e}")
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