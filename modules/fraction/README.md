# fraction

Exact fractions (rational numbers). A fraction is a dictionary with `num` and `den`, always in lowest terms, so two equal fractions are always the same.

## functions

- `frac(n, d)`: Makes a fraction n/d in lowest terms.
- `frac_int(n)`: Makes a fraction from a whole number.
- `frac_from_float(x)`: Makes a fraction with the exact value of a float. So 0.1 does not give 1/10.
- `frac_parse(text)`: Makes a fraction from text like "3/4", "-7", "1.25" or "2e3".
- `frac_str(f)`: Gives the fraction as text like "3/4".
- `frac_to_float(f)`: Changes the fraction to a float.
- `frac_to_decimal(f, places)`: Gives the fraction as decimal text with exactly `places` digits after the point (halves round to even).
- `frac_add(a, b)`: Adds two fractions.
- `frac_sub(a, b)`: Subtracts b from a.
- `frac_mul(a, b)`: Multiplies two fractions.
- `frac_div(a, b)`: Divides a by b.
- `frac_neg(a)`: Changes the sign of the fraction.
- `frac_abs(a)`: Gives the fraction without its minus sign.
- `frac_pow(a, n)`: Raises the fraction to the whole number power n. A negative n uses the reciprocal.
- `frac_sum(items)`: Adds all fractions in a list.
- `frac_product(items)`: Multiplies all fractions in a list.
- `frac_cmp(a, b)`: Gives -1 if a is smaller than b, 0 if equal, 1 if bigger.
- `frac_eq(a, b)`: Says TRUE if the two fractions are equal.
- `frac_lt(a, b)`: Says TRUE if a is smaller than b.
- `frac_le(a, b)`: Says TRUE if a is smaller than or equal to b.
- `frac_min(a, b)`: Gives the smaller of the two fractions.
- `frac_max(a, b)`: Gives the bigger of the two fractions.
- `frac_is_integer(a)`: Says TRUE if the fraction is a whole number.
- `frac_floor(a)`: Rounds down to a whole number.
- `frac_ceil(a)`: Rounds up to a whole number.
- `frac_trunc(a)`: Cuts off the fraction part (rounds toward zero).
- `frac_round(a, digits)`: Rounds the fraction. digits = 0 gives a whole number. Other digits give a fraction rounded to that many places.
- `frac_limit_denominator(a, max_den)`: Gives the closest fraction to `a` whose bottom number is at most `max_den`.
- `frac_continued(a)`: Gives the continued fraction terms of the fraction as a list.
- `frac_from_continued(terms)`: Makes a fraction from a list of continued fraction terms.
