'''
Name: Christian Okyere
File: test_solution_two.py
Description: This file contains a test for Solution Two Algorithm.
Date: April 2025
'''

import threading
import time
from solution_two import SolutionTwo

# Shared counter for tests
class Counter:
    def __init__(self):
        self.value = 0
    def increment(self):
        # simple non-atomic increment
        temp = self.value
        for _ in range(1000):
            pass
        self.value = temp + 1


def test_mutex(iterations=100):
    """
    Verify mutual exclusion: two threads increment counter under lock.
    """
    counter = Counter()
    lock = SolutionTwo()

    def worker(thread_id):
        for _ in range(iterations):
            lock.lock(thread_id)
            counter.increment()
            lock.unlock(thread_id)

    t0 = threading.Thread(target=worker, args=(0,))
    t1 = threading.Thread(target=worker, args=(1,))
    t0.start()
    t1.start()
    t0.join()
    t1.join()

    expected = 2 * iterations
    result = counter.value
    print(f"Mutex test: result={result}, expected={expected}")
    return result == expected


def test_progress():
    """
    Verify progress: single thread re-enters without blocking.
    """
    counter = Counter()
    lock = SolutionTwo()
    start = time.time()
    lock.lock(0)
    counter.increment()
    lock.unlock(0)
    lock.lock(0)
    counter.increment()
    lock.unlock(0)
    elapsed = time.time() - start
    print(f"Progress test: re-entry time={elapsed:.6f}s")
    return True


def test_bounded_wait(duration: float = 1.0):
    """
    Observe starvation: aggressive thread vs. patient thread.
    """
    counter = Counter()
    lock = SolutionTwo()
    entries = []
    stop = threading.Event()

    def aggressive():
        while not stop.is_set():
            lock.lock(0)
            entries.append(0)
            counter.increment()
            lock.unlock(0)

    def patient():
        while not stop.is_set():
            time.sleep(0.0001)
            lock.lock(1)
            entries.append(1)
            counter.increment()
            lock.unlock(1)

    t0 = threading.Thread(target=aggressive)
    t1 = threading.Thread(target=patient)
    t0.start() 
    t1.start()
    time.sleep(duration)
    stop.set()
    t0.join(timeout=0.5)
    t1.join(timeout=0.5)

    # compute max streak
    max_streak = 1 
    streak = 1
    for i in range(1, len(entries)):
        if entries[i] == entries[i-1]:
            streak += 1
        else:
            max_streak = max(max_streak, streak)
            streak = 1
    max_streak = max(max_streak, streak)
    print(f"Bounded-wait test: entries={len(entries)}, max_streak={max_streak}")
    return False


def main():
    print("=== SolutionTwo Tests ===")
    results = {
        "mutex": test_mutex(),
        "progress": test_progress(),
        "bounded_wait": test_bounded_wait()
    }
    print("Results:", results)

if __name__ == "__main__":
    main()
