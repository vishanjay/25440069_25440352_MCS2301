# The argument uses the caller's floor in both modes. The body may see 10 or 3.
# expect ast: (let floor 10 (fun clamp n (max n floor) (let floor 3 (call clamp (+ floor 1)))))
# expect check: OK
# expect static: 10
# expect dynamic: 4
let floor = 10 in
let fun clamp(n) = max(n, floor) in
let floor = 3 in
clamp(floor + 1)
