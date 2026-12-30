# The parameter of award shadows the bonus used by score.
# expect ast: (let bonus 1 (fun score points (+ points bonus) (fun award bonus (call score 10) (call award 5))))
# expect check: OK
# expect static: 11
# expect dynamic: 15
let bonus = 1 in
let fun score(points) = points + bonus in
let fun award(bonus) = score(10) in
award(5)
