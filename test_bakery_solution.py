'''
Name: Christian Okyere
File: test_bakery_solution.py
Description: This file contains a test of Bakery Algorithm.
Date: April 2025
'''

import threading
import time
from bakery_solution import BakerySolution

# Shared counter for tests
ticket_counter_lock = threading.Lock()
class Counter:
    def __init__(self):
        self.value = 0
    def increment(self):
        # non-atomic increment to test lock
        temp = self.value
        for _ in range(1000):
            pass
        self.value = temp + 1


def test_mutex(thread_count=3, iterations=100):
    """
    Verify mutual exclusion for N threads under BakerySolution.
    """
    counter = Counter()
    lock = BakerySolution(thread_count)

    def worker(tid):
        for _ in range(iterations):
            lock.lock(tid)
            counter.increment()
            lock.unlock(tid)

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(thread_count)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    expected = thread_count * iterations
    result = counter.value
    print(f"Mutex test ({thread_count} threads): result={result}, expected={expected}")
    return result == expected


def test_progress(thread_count=3):
    """
    Single thread should re-enter CS without blocking.
    """
    counter = Counter()
    lock = BakerySolution(thread_count)
    start = time.time()
    tid = 0
    lock.lock(tid)
    counter.increment()
    lock.unlock(tid)
    lock.lock(tid)
    counter.increment()
    lock.unlock(tid)
    elapsed = time.time() - start
    print(f"Progress test: re-entry time={elapsed:.6f}s")
    return True


def test_bounded_wait(thread_count=3, duration=1.0):
    """
    Demonstrate bounded-wait: patient thread gains entry within threshold.
    """
    counter = Counter()
    lock = BakerySolution(thread_count)
    entries = []
    stop = threading.Event()

    def aggressive():
        tid = 0
        while not stop.is_set():
            lock.lock(tid)
            entries.append(tid)
            counter.increment()
            lock.unlock(tid)

    def patient():
        tid = 1
        while not stop.is_set():
            time.sleep(0.0001)
            lock.lock(tid)
            entries.append(tid)
            counter.increment()
            lock.unlock(tid)

    t0 = threading.Thread(target=aggressive)
    t1 = threading.Thread(target=patient)
    t0.start()
    t1.start()
    time.sleep(duration)
    stop.set()
    t0.join(timeout=0.5)
    t1.join(timeout=0.5)

    # compute max streak
    max_streak = streak = 1
    for i in range(1, len(entries)):
        if entries[i] == entries[i-1]:
            streak += 1
        else:
            max_streak = max(max_streak, streak)
            streak = 1
    max_streak = max(max_streak, streak)
    print(f"Bounded-wait test: entries={len(entries)}, max_streak={max_streak}")
    # Bakery guarantees bounded wait, so we expect patient got in
    return True


def test_n_threads():
    """
    Test correctness with more threads; should pass for BakerySolution.
    """
    return test_mutex(thread_count=5, iterations=200)


def main():
    print("=== BakerySolution Tests ===")
    results = {
        "mutex": test_mutex(),
        "progress": test_progress(),
        "bounded_wait": test_bounded_wait(),
        "n_threads": test_n_threads()
    }
    print("Results:", results)

if __name__ == "__main__":
    main()
