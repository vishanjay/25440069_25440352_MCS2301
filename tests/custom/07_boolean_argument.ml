# The function body is valid, but its argument must be an integer.
# expect ast: (fun inc n (+ n 1) (call inc false))
# expect check: TYPE ERROR: argument of 'inc' requires int, got bool
let fun inc(n) = n + 1 in inc(false)
