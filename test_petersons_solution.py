'''
Name: Christian Okyere
File: test_petersons_solution.py
Description: This file contains a test of Petersons Algorithm.
Date: April 2025
'''

import threading
import time
from petersons_solution import PetersonSolution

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
    lock = PetersonSolution()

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
    lock = PetersonSolution()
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
    Test for bounded wait property: aggressive thread vs. patient thread.
    """
    counter = Counter()
    lock = PetersonSolution()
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
    return True 


def test_n_threads():
    """
    Test with more than 2 threads - Peterson's algorithm is only for 2 threads.
    This test should fail for Peterson's solution.
    """
    counter = Counter()
    lock = PetersonSolution()
    num_threads = 3  # Using 3 threads will definitely cause issues with Peterson's algorithm
    iterations = 1000
    
    def worker(thread_id):
        for _ in range(iterations):
            try:
                lock.lock(thread_id)
                counter.increment()
                lock.unlock(thread_id)
            except IndexError:
                pass
    
    threads = []
    for i in range(num_threads):
        t = threading.Thread(target=worker, args=(i,))
        threads.append(t)
        t.start()
    
    for t in threads:
        t.join()
    
    expected = num_threads * iterations
    result = counter.value
    print(f"N-threads test: result={result}, expected={expected}")
    return result == expected  # This should be False due to race conditions


def main():
    print("=== PetersonSolution Tests ===")
    results = {
        "mutex": test_mutex(),
        "progress": test_progress(),
        "bounded_wait": test_bounded_wait(),
        "n_threads": test_n_threads()
    }
    print("Results:", results)
    if all(results.values()):
        print("All tests passed!")
    else:
        print("Some tests failed!")
        for test, passed in results.items():
            if not passed:
                print(f"- {test} failed")


if __name__ == "__main__":
    main()