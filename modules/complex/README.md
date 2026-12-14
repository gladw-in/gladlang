# complex

Maths with complex numbers. A complex number is a dictionary with a real part (`re`) and an imaginary part (`im`).

## functions

- `cx(re, im)`: Makes a complex number from a real part and an imaginary part.
- `cx_real(x)`: Makes a complex number from a real number (the imaginary part is 0).
- `cx_polar(r, theta)`: Makes a complex number from a length r and an angle theta.
- `cx_str(z)`: Gives the complex number as text like (1+2j).
- `cx_add(a, b)`: Adds two complex numbers.
- `cx_sub(a, b)`: Subtracts b from a.
- `cx_mul(a, b)`: Multiplies two complex numbers.
- `cx_div(a, b)`: Divides a by b.
- `cx_neg(a)`: Changes the sign of the complex number.
- `cx_conj(a)`: Gives the conjugate (the imaginary part changes sign).
- `cx_eq(a, b)`: Says TRUE if both parts are equal.
- `cx_abs(z)`: Gives the length of the complex number.
- `cx_phase(z)`: Gives the angle of the complex number.
- `cx_to_polar(z)`: Gives [length, angle] of the complex number.
- `cx_is_close(a, b, rel_tol, abs_tol)`: Says TRUE if two complex numbers are almost equal, within the tolerances.
- `cx_powi(z, n)`: Raises a complex number to a whole number power n.
- `cx_exp(z)`: Works out e to the power z.
- `cx_log(z)`: Works out the natural log of a complex number.
- `cx_log10(z)`: Works out the log base 10 of a complex number.
- `cx_sqrt(z)`: Works out the square root of a complex number.
- `cx_pow(z, w)`: Raises complex number z to the power of complex number w.
- `cx_sinh(z)`: Works out the hyperbolic sin of a complex number.
- `cx_cosh(z)`: Works out the hyperbolic cos of a complex number.
- `cx_tanh(z)`: Works out the hyperbolic tan of a complex number.
- `cx_sin(z)`: Works out the sin of a complex number.
- `cx_cos(z)`: Works out the cos of a complex number.
- `cx_tan(z)`: Works out the tan of a complex number.
- `cx_nth_roots(z, n)`: Gives all n roots of a complex number as a list.
- `cx_quadratic(a, b, c)`: Gives the two roots of `a*x^2 + b*x + c = 0`.
