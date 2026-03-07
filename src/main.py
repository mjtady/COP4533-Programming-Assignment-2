from eviction import EvictionPolicy

def main():
    with open('data/example.in', 'r') as file:
        data = file.read().split()
        k = int(data[0])  # cache size
        m = int(data[1])  # number of requests
        requests = list(map(int, data[2:2+m]))  # list of requests

        # eviction policies requested
        fifoMisses = EvictionPolicy.fifo(k, requests)
        lruMisses = EvictionPolicy.lru(k, requests)
        optffMisses = EvictionPolicy.optff(k, requests)

        print(f"FIFO: {fifoMisses}")
        print(f"LRU: {lruMisses}")
        print(f"OPTFF: {optffMisses}")

if __name__ == "__main__":
    main()