
'''
Name: Christian Okyere
File: petersons_solution.py
Description: This file contains implementation of Peterson Algorithm.
Date: April 2025
'''

class PetersonSolution:

    def __init__(self):
        self.flags = [False, False]
        self.turn = 0

    def lock(self, thread_id):
        other = 1 - thread_id
        # express interest
        self.flags[thread_id] = True
        # yield priority to other
        self.turn = other
        # wait until either other is not interested or it's our turn
        while self.flags[other] and self.turn == other:
            pass

    def unlock(self, thread_id):
        # lower interest
        self.flags[thread_id] = False