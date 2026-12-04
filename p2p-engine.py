import asyncio, ifaddr, socket

async def main():
    print("=> Avaible IP addresses")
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
                target: tuple = input("=> Enter IP & Port (e.g. 192.168.0.2:53200)\n>").split(':')
                # try:
                target[1] = int(target[1])
                # except
                sock.bind(target)
                break
            except OverflowError:
                print("ERROR_INNACCESSABLE_PORT")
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

if __name__=='__main__':
    main()