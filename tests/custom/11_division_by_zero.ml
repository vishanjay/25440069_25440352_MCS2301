# This expression type-checks. Evaluating the denominator produces zero.
# expect ast: (let x 3 (/ 12 (- x 3)))
# expect check: OK
# expect static: RUNTIME ERROR: division by zero
# expect dynamic: RUNTIME ERROR: division by zero
let x = 3 in 12 / (x - 3)
