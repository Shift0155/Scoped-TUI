import asyncio, ifaddr, socket
print("=> IP Addresses")
for adapter in ifaddr.get_adapters():
    for ip in adapter.ips:
        if not ip.is_IPv4:
            continue
        else:
            print(f"{adapter.nice_name} -> {ip.nice_name}: {ip.ip}")

print('\n')

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    while True:
        try:
            target = (input("Addr (None for any aviable)\n=> "),int(input("Port (required)\n=> ")))
            sock.bind(target)
            break
        except OverflowError:
            print("ERROR_INNACCESSABLE_BIND_PORT")
            continue
        except OSError:
            print("ERROR_CANNOT_BIND")
    sock.listen()
    conn, addr = sock.accept()
    with conn:
        print(f"CONNECTION_SUCCESSFUL ({addr})")
        while conn:
            data = conn.recv(1024)
            if not data: break
            conn.sendall(data)