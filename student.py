import numpy as np

def main():
   
    print("Creating an array:")
    arr = np.array([10, 20, 30, 40, 50])
    print("Array:", arr)


    print("\nArithmetic operations:")
    print("Add 5 to each element:", arr + 5)
    print("Multiply each element by 2:", arr * 2)
    print("Square each element:", arr ** 2)


    print("\nReshaping the array:")
    reshaped_arr = arr.reshape(1, 5)  
    print("Reshaped array:\n", reshaped_arr)

  
    print("\nSlicing the array:")
    print("First 3 elements:", arr[:3])
    print("Last 2 elements:", arr[-2:])

    print("\nAggregation operations:")
    print("Sum of all elements:", np.sum(arr))
    print("Mean of all elements:", np.mean(arr))
    print("Maximum value:", np.max(arr))
    print("Minimum value:", np.min(arr))

    print("\nMatrix operations:")
    matrix_a = np.array([[1, 2], [3, 4]])
    matrix_b = np.array([[5, 6], [7, 8]])
    print("Matrix A:\n", matrix_a)
    print("Matrix B:\n", matrix_b)
    print("Matrix addition:\n", matrix_a + matrix_b)
    print("Matrix multiplication:\n", np.dot(matrix_a, matrix_b))

   
    print("\nLogical operations:")
    print("Elements greater than 25:", arr[arr > 25])

if __name__ == "__main__":
    main()

