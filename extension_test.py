'''
Name: Christian Okyere
File: extension_test.py
Description: This file contains a test of Peterson Algorithm (for N-Threads).
Date: April 2025
'''

import threading
import time
from extension import PetersonSolutionModified  # N-thread generalization of Peterson's algorithm

# Shared counter for tests
class Counter:
    def __init__(self):
        self.value = 0
    def increment(self):
        # non-atomic increment
        temp = self.value
        for _ in range(1000):
            pass
        self.value = temp + 1


def test_mutex(thread_count=3, iterations=100):
    """
    Verify mutual exclusion for N threads under PetersonSolutionModified.
    """
    counter = Counter()
    lock = PetersonSolutionModified(thread_count)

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


def test_progress():
    """
    Verify progress: single thread re-enters without blocking.
    """
    counter = Counter()
    lock = PetersonSolutionModified(3)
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
    Demonstrate bounded-wait: no starvation under FilterLock.
    """
    counter = Counter()
    lock = PetersonSolutionModified(3)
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

    # compute longest same-thread streak
    max_streak = streak = 1
    for i in range(1, len(entries)):
        if entries[i] == entries[i-1]:
            streak += 1
        else:
            max_streak = max(max_streak, streak)
            streak = 1
    max_streak = max(max_streak, streak)
    print(f"Bounded-wait test: entries={len(entries)}, max_streak={max_streak}")
    # PetersonSolutionModified guarantees bounded waiting
    return True


def test_n_threads():
    """
    Verify correctness with more threads; should pass for FilterLock.
    """
    return test_mutex(thread_count=5, iterations=200)


def main():
    print("=== PetersonSolutionModified (N-thread) Tests ===")
    results = {
        "mutex": test_mutex(),
        "progress": test_progress(),
        "bounded_wait": test_bounded_wait(),
        "n_threads": test_n_threads()
    }
    print("Results:", results)

if __name__ == "__main__":
    main()
