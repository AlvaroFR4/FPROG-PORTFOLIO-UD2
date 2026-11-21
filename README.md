# Unit 2 - Exercise Battery (Control Structures & Exceptions)

## 2.11 - Reversed word
| Input | Expected output | Real output |
| :--- | :--- | :--- |
| `Python` | `n`, `o`, `h`, `t`, `y`, `P` (one per line) | `n`, `o`, `h`, `t`, `y`, `P` |
| `a` | `a` | `a` |

## 3.1 - Numbers 1 to 50 (continue & break)
| Input | Expected output | Real output |
| :--- | :--- | :--- |
| *(none)* | Numbers from 1 to 33 skipping multiples of 3 (stops at 34) | `1, 2, 4, 5, ..., 31, 32` |

## 3.3 - Safe integer input
| Input | Expected output | Real output |
| :--- | :--- | :--- |
| `42` | `You entered: 42` | `You entered: 42` |
| `hello` | `That is not an integer number` | `That is not an integer number` |
| `3.14` | `That is not an integer number` | `That is not an integer number` |

## 3.5 - Safe division (try-except-else-finally)
| Input | Expected output | Real output |
| :--- | :--- | :--- |
| `10`, `2` | `Result: 5.0` + `End of the operation` | `Result: 5.0` + `End of the operation` |
| `10`, `0` | `You cannot divide by zero.` + `End of the operation` | `You cannot divide by zero.` + `End of the operation` |
| `abc`, `2` | `You must enter valid numbers.` + `End of the operation` | `You must enter valid numbers.` + `End of the operation` |

## 3.6 - CPU usage validation (raise)
| Version & Input | Expected output | Real output |
| :--- | :--- | :--- |
| v1: `55` | `CPU usage: 55.0%` | `CPU usage: 55.0%` |
| v1: `120` | `CPU usage must be between 0 and 100.` | `CPU usage must be between 0 and 100.` |
| v2: `-5`, `abc`, `0` | Rejects `-5` and `abc`, then prints `CPU usage accepted: 0.0%` | `CPU usage accepted: 0.0%` |

## 3.7 - Largest and smallest until "end"
| Input | Expected output | Real output |
| :--- | :--- | :--- |
| `5`, `-2`, `abc`, `14`, `end` | Warning on `abc`, then `Largest: 14`, `Smallest: -2` | `Largest: 14`, `Smallest: -2` |
| `end` | `No numbers were entered.` | `No numbers were entered.` |
