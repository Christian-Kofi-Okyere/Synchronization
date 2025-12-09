'''
Name: Christian Okyere
File: test_solution_one.py
Description: This file contains a test for Solution One Algorithm.
Date: April 2025
'''

import threading
import time
from solution_one import SolutionOne

# shared counter
gx = 0

# increment without extra locking so we test SolutionOne

def increment():
    global x
    x += 1


def thread_task(lock: SolutionOne, thread_id: int, iterations: int):
    for _ in range(iterations):
        lock.lock(thread_id)
        increment()
        # simulate work in CS
        time.sleep(0.0001)
        lock.unlock(thread_id)


def test_mutex(iterations=10000):
    """
    Two threads increment x under SolutionOne; prints result each iteration.
    """
    global x
    x = 0
    lock = SolutionOne()

    t1 = threading.Thread(target=thread_task, args=(lock, 0, iterations))
    t2 = threading.Thread(target=thread_task, args=(lock, 1, iterations))

    t1.start()
    t2.start()
    t1.join()
    t2.join()

    expected = 2 * iterations
    if x == expected:
        print(f"Mutex test passed: x == {x}")
    else:
        print(f"Mutex test failed: x == {x}, expected {expected}")


def test_progress_single(thread_id=0):
    """
    Single thread enters twice; prints timing.
    """
    global x
    x = 0
    lock = SolutionOne()

    def lonely_task():
        # first entry
        lock.lock(thread_id)
        increment()
        lock.unlock(thread_id)

        # second entry
        start = time.time()
        lock.lock(thread_id)
        increment()
        lock.unlock(thread_id)
        elapsed = time.time() - start
        print(f"Single-thread re-entry took {elapsed:.6f}s")

    t = threading.Thread(target=lonely_task)
    t.start()
    t.join(1.0)
    if t.is_alive():
        print("Progress test failed: single thread starved")
    else:
        print("Progress test passed: single thread made progress")


if __name__ == "__main__":
    # run mutex test multiple times
    for i in range(5):
        print(f"--- mutex trial {i} ---")
        test_mutex(iterations=500)

    print("\n--- progress test ---")
    test_progress_single()
