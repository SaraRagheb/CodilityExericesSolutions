
from typing import List


def num_of_distinct(A: List[int]) -> int:
        """
        Computes the number of distinct values in an integer array.

        Args:
            A (List[int]): A list of integers of length N within the range [0..100,000],
                           where each element is within [-1,000,000..1,000,000].

        Returns:
            int: The count of unique/distinct values present in the array.
        """
        if not A:
            return 0
            
        # Using a set automatically filters out duplicate values in O(N) time.
        return len(set(A))

def main():
    # Test case provided in the problem description
    sample_array = [2, 1, 1, 2, 3, 1]
    print(num_of_distinct(sample_array))  # Expected output: 3

if __name__ == "__main__":
    # Test case provided in the problem description
    main()