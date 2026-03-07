import random

def generate_test_data(filename, k, m, max_request_value):
    
    requests = [random.randint(0, max_request_value) for _ in range(m)]

    with open(filename, 'w') as file:
        file.write(f"{k} {m}\n")
        file.write(' '.join(map(str, requests)) + '\n')

if __name__ == "__main__":
    generate_test_data('data/example.in', 3, 50, 100)