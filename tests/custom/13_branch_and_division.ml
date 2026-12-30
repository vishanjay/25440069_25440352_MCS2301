# Only the chosen branch runs. Integer division truncates toward zero.
# expect ast: (if (not false) (/ (- 0 7) 2) (/ 1 0))
# expect check: OK
# expect static: -3
# expect dynamic: -3
if not false then (0 - 7) / 2 else 1 / 0
