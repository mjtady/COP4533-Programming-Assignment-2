import random
from src.eviction import EvictionPolicy

def generate_test_data(filename, k, m, max_request_value):
    
    requests = [random.randint(0, max_request_value) for _ in range(m)]

    with open(filename, 'w') as file:
        file.write(f"{k} {m}\n")
        file.write(' '.join(map(str, requests)) + '\n')
    
def generate_test_data_output(filename):
    with open('data/example.in', 'r') as file:
        data = file.read().split()
        k = int(data[0])  # cache size
        m = int(data[1])  # number of requests
        requests = list(map(int, data[2:2+m]))  # list of requests

        fifoMisses = EvictionPolicy.fifo(k, requests)
        lruMisses = EvictionPolicy.lru(k, requests)
        optffMisses = EvictionPolicy.optff(k, requests)

    with open(filename, 'w') as out_file:
        out_file.write(f"{fifoMisses}\n")
        out_file.write(f"{lruMisses}\n")
        out_file.write(f"{optffMisses}\n")

if __name__ == "__main__":
    generate_test_data('data/example.in', 3, 50, 100)
    generate_test_data_output('data/example.out')