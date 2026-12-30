# An odd d1 makes exponentiation left-associative.
# expect ast: (- (- (^ (^ 2 3) 2) 4) (* 1 9))
# expect check: OK
# expect static: 51
# expect dynamic: 51
2 ^ 3 ^ 2 - 4 - 1 * 9
