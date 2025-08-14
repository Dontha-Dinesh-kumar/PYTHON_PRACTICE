import array
arr = array.array('i', [10, 20, 30])
print(arr.buffer_info())  # (starting memory address, number of elements)
