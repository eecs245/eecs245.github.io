"""EECS 245 Homework 10, Problem 8. PageRank reference implementations."""


import numpy as np


def create_adjacency(network):
    n = max(network.keys())
    matrix = np.zeros((n, n))
    for key in network:
        for val in network[key]:
            matrix[val-1][key-1] = 1 / len(network[key])
    return matrix


def compute_scores(matrix):
    n = matrix.shape[0]
    v = np.linalg.matrix_power(matrix, 100) @ np.ones(n)
    return v / v.sum()


def pagerank(matrix):
    probs = compute_scores(matrix)
    return list(np.argsort(probs)[::-1] + 1)
