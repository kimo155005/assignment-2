def generate_combinations(lists):
    results = [[]]
    for lst in lists:
        new_results = []
        for prefix in results:
            for item in lst:
                new_results.append(prefix + [item])
        results = new_results
    return results


K, M = map(int, input().split())

lists = []
for _ in range(K):
    data = list(map(int, input().split()))
    elements = data[1:] 
    lists.append(elements)


all_combinations = generate_combinations(lists)

max_s = 0
for combination in all_combinations:
    total = sum(x ** 2 for x in combination)  
    s = total % M
    if s > max_s:
        max_s = s

print(max_s)

input("Press Enter to exit...")