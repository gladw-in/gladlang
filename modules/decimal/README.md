# decimal

Exact decimal maths, so 1.10 + 2.2 gives exactly 3.30. A decimal is a dictionary with a whole number `coef` and a whole number `exp`, and it means `coef * 10^exp`.

## functions

- `dec(text)`: Makes a decimal from text like "1.10", "-0.5" or "1e3".
- `dec_int(n)`: Makes a decimal from a whole number.
- `dec_from_float(x)`: Makes a decimal with the exact value of a float. So 0.1 gives its long binary value, not 0.1.
- `dec_str(d)`: Gives the decimal as text. It uses plain digits when the exponent is small, and the E form if not.
- `dec_plain(d)`: Gives the decimal as text without an exponent, like 1000 or 0.0000001.
- `dec_to_float(d)`: Changes the decimal to a float.
- `dec_add(a, b)`: Adds two decimals.
- `dec_sub(a, b)`: Subtracts b from a.
- `dec_mul(a, b)`: Multiplies two decimals.
- `dec_neg(a)`: Changes the sign of the decimal.
- `dec_abs(a)`: Gives the decimal without its minus sign.
- `dec_pow(a, n)`: Raises the decimal to the whole number power n.
- `dec_sum(items)`: Adds all decimals in a list.
- `dec_cmp(a, b)`: Gives -1 if a is smaller than b, 0 if equal, 1 if bigger.
- `dec_eq(a, b)`: Says TRUE if the two decimals have the same value.
- `dec_lt(a, b)`: Says TRUE if a is smaller than b.
- `dec_le(a, b)`: Says TRUE if a is smaller than or equal to b.
- `dec_min(a, b)`: Gives the smaller of the two decimals.
- `dec_max(a, b)`: Gives the bigger of the two decimals.
- `dec_div(a, b, scale, mode)`: Divides a by b and rounds to `scale` decimal places (-2 rounds to hundreds). `mode` is the rounding mode.
- `dec_quantize(d, scale, mode)`: Gives the same value with exactly `scale` decimal places. Zeros are added, or extra digits are rounded away.
- `dec_round_sig(d, digits, mode)`: Rounds to `digits` important digits. It does nothing if there are fewer already.
- `dec_normalize(d)`: Removes zeros at the end: 1.10 becomes 1.1.
- `dec_sign(d)`: Gives -1, 0 or 1 for a negative, zero or positive decimal.
- `dec_scale(d)`: Gives the number of digits after the decimal point.
- `dec_precision(d)`: Gives how many digits the decimal has in total.
- `dec_is_integer(d)`: Says TRUE if the decimal has no fraction part.
- `dec_floor(d)`: Rounds down to a whole number.
- `dec_ceil(d)`: Rounds up to a whole number.
- `dec_to_int(d)`: Cuts off the fraction part and gives a whole number.
- `dec_sqrt(d, digits)`: Gives the square root, rounded to `digits` important digits.
