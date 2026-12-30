# The inner binding uses the outer integer x and shadows it with a boolean.
# expect ast: (let x 3 (let x (<= x 4) (if (!= x false) (max 2 5) 0)))
# expect check: OK
# expect static: 5
# expect dynamic: 5
let x = 3 in
let x = x <= 4 in
if x != false then max(2, 5) else 0
