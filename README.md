# MiniLang interpreter

MCS2301 Principles of Programming Languages

| Group member | Index number |
| --- | --- |
| V D Jayasinghearachchi | 25440069 |
| G C Samarasekara | 25440352 |

**Unlisted YouTube demonstration** [[Video](https://youtu.be/rL_MFZ4zhpU)]

## Running the project

Run these commands from the repository root with Python 3.10 or newer. The implementation uses only the standard library and requires no build step.

```sh
python --version
python run_tests.py
```

The runner reads the expected outputs from the `# expect` comments in each program and regenerates `results.txt`. The full suite has 57 checks across 5 public and 13 custom programs. To run only the public tests while preserving the full results, use the following command.

```sh
python run_tests.py tests/public --out public-results.txt
```

## Variant

The smaller index gives d1 = 9 and the larger gives d2 = 2. Powers group to the left, so `2 ^ 3 ^ 2` evaluates to `64`. The extra constructs are the comparisons `<=` and `!=` and the two-argument function `max`. See `grammar.ebnf` and `parse_tree.txt` for the syntax and the three required parse trees.

## Individual test commands

Use `ast` to print the abstract syntax tree, `check` to check types and `run` to evaluate in either scoping mode. A parse error stops a program before type checking. A type error stops evaluation. The two runtime error tests pass type checking and fail during evaluation as expected. An individual command that reports an expected error returns exit code 1.

### Public programs

#### `01_arithmetic.ml`

```sh
python minilang.py ast tests/public/01_arithmetic.ml
python minilang.py check tests/public/01_arithmetic.ml
python minilang.py run tests/public/01_arithmetic.ml --scope=static
python minilang.py run tests/public/01_arithmetic.ml --scope=dynamic
```

#### `02_let_if.ml`

```sh
python minilang.py ast tests/public/02_let_if.ml
python minilang.py check tests/public/02_let_if.ml
python minilang.py run tests/public/02_let_if.ml --scope=static
python minilang.py run tests/public/02_let_if.ml --scope=dynamic
```

#### `03_scoping.ml`

```sh
python minilang.py ast tests/public/03_scoping.ml
python minilang.py check tests/public/03_scoping.ml
python minilang.py run tests/public/03_scoping.ml --scope=static
python minilang.py run tests/public/03_scoping.ml --scope=dynamic
```

#### `04_type_error.ml`

```sh
python minilang.py ast tests/public/04_type_error.ml
python minilang.py check tests/public/04_type_error.ml
```

#### `05_parse_error.ml`

```sh
python minilang.py ast tests/public/05_parse_error.ml
```

### Custom programs

#### `01_power.ml`

```sh
python minilang.py ast tests/custom/01_power.ml
python minilang.py check tests/custom/01_power.ml
python minilang.py run tests/custom/01_power.ml --scope=static
python minilang.py run tests/custom/01_power.ml --scope=dynamic
```

#### `02_comparisons.ml`

```sh
python minilang.py ast tests/custom/02_comparisons.ml
python minilang.py check tests/custom/02_comparisons.ml
python minilang.py run tests/custom/02_comparisons.ml --scope=static
python minilang.py run tests/custom/02_comparisons.ml --scope=dynamic
```

#### `03_max.ml`

```sh
python minilang.py ast tests/custom/03_max.ml
python minilang.py check tests/custom/03_max.ml
python minilang.py run tests/custom/03_max.ml --scope=static
python minilang.py run tests/custom/03_max.ml --scope=dynamic
```

#### `04_chained_comparison.ml`

```sh
python minilang.py ast tests/custom/04_chained_comparison.ml
```

#### `05_max_missing_comma.ml`

```sh
python minilang.py ast tests/custom/05_max_missing_comma.ml
```

#### `06_mixed_inequality.ml`

```sh
python minilang.py ast tests/custom/06_mixed_inequality.ml
python minilang.py check tests/custom/06_mixed_inequality.ml
```

#### `07_boolean_argument.ml`

```sh
python minilang.py ast tests/custom/07_boolean_argument.ml
python minilang.py check tests/custom/07_boolean_argument.ml
```

#### `08_shadowing.ml`

```sh
python minilang.py ast tests/custom/08_shadowing.ml
python minilang.py check tests/custom/08_shadowing.ml
python minilang.py run tests/custom/08_shadowing.ml --scope=static
python minilang.py run tests/custom/08_shadowing.ml --scope=dynamic
```

#### `09_scope_floor.ml`

```sh
python minilang.py ast tests/custom/09_scope_floor.ml
python minilang.py check tests/custom/09_scope_floor.ml
python minilang.py run tests/custom/09_scope_floor.ml --scope=static
python minilang.py run tests/custom/09_scope_floor.ml --scope=dynamic
```

#### `10_scope_bonus.ml`

```sh
python minilang.py ast tests/custom/10_scope_bonus.ml
python minilang.py check tests/custom/10_scope_bonus.ml
python minilang.py run tests/custom/10_scope_bonus.ml --scope=static
python minilang.py run tests/custom/10_scope_bonus.ml --scope=dynamic
```

#### `11_division_by_zero.ml`

```sh
python minilang.py ast tests/custom/11_division_by_zero.ml
python minilang.py check tests/custom/11_division_by_zero.ml
python minilang.py run tests/custom/11_division_by_zero.ml --scope=static
python minilang.py run tests/custom/11_division_by_zero.ml --scope=dynamic
```

#### `12_negative_exponent.ml`

```sh
python minilang.py ast tests/custom/12_negative_exponent.ml
python minilang.py check tests/custom/12_negative_exponent.ml
python minilang.py run tests/custom/12_negative_exponent.ml --scope=static
python minilang.py run tests/custom/12_negative_exponent.ml --scope=dynamic
```

#### `13_branch_and_division.ml`

```sh
python minilang.py ast tests/custom/13_branch_and_division.ml
python minilang.py check tests/custom/13_branch_and_division.ml
python minilang.py run tests/custom/13_branch_and_division.ml --scope=static
python minilang.py run tests/custom/13_branch_and_division.ml --scope=dynamic
```
