# Comparisons cannot be chained. Reject the second operator.
# expect ast: PARSE ERROR at 3:8
1 <= 2 != 3
