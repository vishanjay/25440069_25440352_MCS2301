# != accepts two integers or two booleans, but not a mixed pair.
# expect ast: (!= true 1)
# expect check: TYPE ERROR: != requires matching types, got bool and int
true != 1
