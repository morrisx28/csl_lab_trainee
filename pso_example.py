import numpy as np
import math
import time
import matplotlib.pyplot as plt
import multiprocessing as mp
import threading

class PSO_Algorithm(object):

    def __init__(self):
    	pass

class Partical(object):

    def __init__(self):
    	pass

def PSO_test_run():
	"""
    Please make your pso algorithm can be excute by following scripts.
    Feel free to add arguments when initializing algorithm if it is needed.
    	For example: PSO_Algorithm(dimention_of_variable, variable_range)
    """
    pso = PSO_Algorithm()
    pso.createParticals(10)

    total_epoch = 1000
    for epoch in range(total_epoch):
    	pso.search()

	print(pso.getBestParameter())

if __name__ == "__main__":
    PSO_test_run()