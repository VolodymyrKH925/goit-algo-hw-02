from queue import Queue
import time
import random


request_queue = Queue()

request_id = 1

def generate_request():
    global request_id
    request = f"Заявка №{request_id}"
    request_queue.put(request)
    print(f"Додано: {request}")
    request_id += 1

def process_request():
    if not request_queue.empty():
        request = request_queue.get()
        print(f"[ОПРАЦЮВАННЯ] {request}")
        # Імітація тривалості обробки
        time.sleep(0.3)
        print(f"[ОБРОБЛЕНО] {request}")
    else:
        print("[ОПРАЦЮВАННЯ] Черга порожня — очікую нових заявок.")


def main():
    print("Старт.\n")

    while True:
        start = time.time()
        while time.time() - start < 10:
          new_requests_count = random.randint(0, 3)
          for _ in range(new_requests_count):
                generate_request()

          process_count = random.randint(1, 3)
          for _ in range(process_count):
            process_request()
            time.sleep(0.2)
          time.sleep(0.5)

        # Пауза і питання користувачу
        answer = input("\nПродовжити роботу? (y/n): ").strip().lower()
        if answer == "n":
            print("Завершення роботи...")
            break
        else:
            print("\nПродовжуємо...\n")


if __name__ == "__main__":
    main()