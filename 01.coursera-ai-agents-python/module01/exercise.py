def quicksort(arr):
    """
    Sorts an array using the quicksort algorithm.

    Parameters:
    arr (list): The list of elements to be sorted.

    Returns:
    list: A new sorted list containing the elements of the original list.
    """
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)

import unittest

class TestQuicksort(unittest.TestCase):
    
    def test_empty_list(self):
        self.assertEqual(quicksort([]), [])
        
    def test_single_element(self):
        self.assertEqual(quicksort([1]), [1])
        
    def test_sorted_list(self):
        self.assertEqual(quicksort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])
        
    def test_reverse_sorted_list(self):
        self.assertEqual(quicksort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])
        
    def test_unsorted_list(self):
        self.assertEqual(quicksort([3, 6, 8, 10, 1, 2, 1]), [1, 1, 2, 3, 6, 8, 10])
        
    def test_duplicate_elements(self):
        self.assertEqual(quicksort([2, 3, 2, 2, 1]), [1, 2, 2, 2, 3])
        
    def test_negative_numbers(self):
        self.assertEqual(quicksort([-3, -1, -7, -5]), [-7, -5, -3, -1])
        
if __name__ == "__main__":
    unittest.main()