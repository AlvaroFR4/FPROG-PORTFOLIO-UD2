# Unit 2 - Exercise Battery (Control Structures & Exceptions)

## 2.11 - Reversed word
| Input | Expected output | Real output |
| :--- | :--- | :--- |
| `foreground` | `d`, `n`, `u`, `o`, `r`, `g`, `e`, `r`, `o`, `f` (one per line) | `d`, `n`, `u`, `o`, `r`, `g`, `e`, `r`, `o`, `f` |

## 3.1 - Numbers 1 to 50 (continue & break)
| Input | Expected output | Real output |
| :--- | :--- | :--- |
| *(none)* | Numbers from 1 to 33 skipping multiples of 3 (stops at 34) | `1, 2, 4, 5, ..., 31, 32` |

## 3.3 - Safe integer input
| Input | Expected output | Real output |
| :--- | :--- | :--- |
| `123` | `You entered: 123` | `You entered: 123` |
| `asdf` | `That is not an integer number` | `That is not an integer number` |
| `34.4` | `That is not an integer number` | `That is not an integer number` |

## 3.5 - Safe division (try-except-else-finally)
| Input | Expected output | Real output |
| :--- | :--- | :--- |
| `99`, `3` | `Result: 33.0` + `End of the operation` | `Result: 33.0` + `End of the operation` |
| `5`, `0` | `You cannot divide by zero.` + `End of the operation` | `You cannot divide by zero.` + `End of the operation` |
| `abc` | `You must enter valid numbers.` + `End of the operation` | `You must enter valid numbers.` + `End of the operation` |

## 3.6 - CPU usage validation (raise)
| Version & Input | Expected output | Real output |
| :--- | :--- | :--- |
| v1: `69` | `CPU usage: 69.0%` | `CPU usage: 69.0%` |
| v1: `121` | `ValueError: CPU usage must be between 0 and 100.` | `ValueError: CPU usage must be between 0 and 100.` |
| v2: `69` | `CPU usage: 69.0%` | `CPU usage: 69.0%` |
| v2: `121`, `gdsf`, `50` | Prints `Invalid value, try again` for `121` and `gdsf`, then `CPU usage: 50.0%` | `Invalid value, try again` (x2), then `CPU usage: 50.0%` |

## 3.7 - Largest and smallest until "end"
| Input | Expected output | Real output |
| :--- | :--- | :--- |
| `34`, `56`, `43`, `rw`, `2`, `end` | Prints `Invalid input, ignored.` on `rw`, then `Largest: 56` and `Smallest: 2` | `Invalid input, ignored.`, `Largest: 56`, `Smallest: 2` |
| `end` | `No numbers were entered.` | `No numbers were entered.` |
