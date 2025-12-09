'''
Name: Christian Okyere
File: bakery_solution.py
Description: This file contains implementations of Bakery's Algorithm.
Date: April 2025
'''

class BakerySolution:
    """
    Bakery's algorithm for N threads.
    """
    def __init__(self, thread_count):
        self.thread_count = thread_count
        self.choosing = [False] * thread_count
        self.ticket = [0] * thread_count

    def lock(self, thread_id):

        # phase 1: choosing a ticket
        self.choosing[thread_id] = True
        self.ticket[thread_id] = 1 + max(self.ticket)
        self.choosing[thread_id] = False
        
        # phase 2: wait for turn
        for j in range(self.thread_count):
            if j == thread_id:
                continue
            # wait while j is choosing
            while self.choosing[j]:
                pass
            # wait if j has priority
            while (self.ticket[j] != 0 and
                   (self.ticket[j] < self.ticket[thread_id] or
                    (self.ticket[j] == self.ticket[thread_id] and j < thread_id))):
                pass

    def unlock(self, thread_id: int):
        # release the ticket
        self.ticket[thread_id] = 0