def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    ans = []
    for row in matrix:    
        new_row = []
        for i in row:
            mul = i * scalar
            new_row.append(mul)
        ans.append(new_row)
    return ans
