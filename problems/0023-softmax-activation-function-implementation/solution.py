import math

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    a = sum(math.exp(score-max(scores)) for score in scores)
    return [math.exp(score-max(scores))/a for score in scores]
    pass