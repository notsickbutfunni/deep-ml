def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    means = []
    if mode == 'row':
        for i in matrix:
            ans = sum(i)/len(i)
            means.append(ans)
    elif mode == 'column':
        cols = zip(*matrix)
        for i in cols:
            ans = sum(i)/len(i)
            means.append(ans)       
    return means     