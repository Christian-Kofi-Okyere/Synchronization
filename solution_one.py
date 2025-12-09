'''
Name: Christian Okyere
File: solution_one.py
Description: This file contains the Solution One Algorithm.
Date: April 2025
'''

class SolutionOne:
    def __init__(self):
        # 0 or 1: whose turn it is
        self.turn = 0

    def lock(self, thread_id):
        # busy–wait until it's our turn
        while self.turn != thread_id:
            pass

    def unlock(self, thread_id):
        # hand over turn to the other thread
        self.turn = 1 - thread_id