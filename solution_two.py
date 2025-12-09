'''
Name: Christian Okyere
File: solution_two.py
Description: This file contains the Solution Two Algorithm.
Date: April 2025
'''

class SolutionTwo:

    def __init__(self):
        # flags[0] and flags[1] indicate desire to enter critical section
        self.flags = [False, False]

    def lock(self, thread_id):
        other = 1 - thread_id
        # indicate interest
        self.flags[thread_id] = True
        # wait while other is interested
        while self.flags[other]:
            pass

    def unlock(self, thread_id):
        # remove interest
        self.flags[thread_id] = False