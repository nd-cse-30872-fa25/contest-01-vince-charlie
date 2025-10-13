import sys

def max_bitcoin(servers):
    n = len(servers)
    table = [0]*(n)
    
    if n < 2:
        return servers[0]

    table[0] = servers[0]
    table[1] = max(servers[1], servers[0])

    for i in range(2, n):
        table[i] = max(servers[i] + table[i-2], table[i-1])

    return table[n - 1]


def main():
    lines = [line.strip() for line in sys.stdin if line.strip()]
    for line in lines:
        servers = list(map(int, line.split()))

        print(f'{max_bitcoin(servers)}')
    
if __name__ == "__main__":
    main()