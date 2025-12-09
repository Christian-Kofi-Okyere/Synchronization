'''
Name: Christian Okyere
File: extension.py
Description: This file contains the Peterson Algorithm (for N-Threads).
Date: April 2025
'''

class PetersonSolutionModified:
    def __init__(self, thread_id):
        self.thread_id = thread_id
        self.level = [0] * thread_id
        self.victim = [None] * thread_id    # we only use indices 1…thread_id-1

    def lock(self, thread_id):
        for lvl in range(1, self.thread_id):
            self.level[thread_id] = lvl
            self.victim[lvl] = thread_id
            # wait until no thread is at same-or-higher level and I'm victim
            while any(
                k != thread_id and self.level[k] >= lvl and self.victim[lvl] == thread_id
                for k in range(self.thread_id)
            ):
                pass

    def unlock(self, thread_id):
        self.level[thread_id] = 0
