from unittest import TestCase

from rdkit.ML.Cluster.ClusterUtils import SplitIntoNClusters


def test_positive_clusters():
    for method in (True, False):
        for n in (0, -1):
            with TestCase().assertRaises(ValueError):
                SplitIntoNClusters([1, 2], n, breadthFirst=method)
