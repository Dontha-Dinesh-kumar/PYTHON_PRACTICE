n, k = map(int, input().split())
scores = list(map(int, input().split()))

threshold = scores[k - 1]  # Score of the k-th place
advancers = sum(1 for score in scores if score >= threshold and score > 0)

print(advancers)
