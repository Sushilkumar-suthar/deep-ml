def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    if len(a)>0 and len(b)>0:
        result = []
        for i in range(len(a)):
            r = 0
            if len(a[i])!=len(b):return -1

            for j in range(len(a[i])):
                r+= b[j]*a[i][j]
            result.append(r)
        return result
    else:
        return -1