# linalg

Vectors and matrices. A vector is a list of numbers, and a matrix is a list of rows, for example `[[1, 2], [3, 4]]`.

## functions

- `la_copy(A)`: Makes a copy of a matrix.
- `la_zeros(r, c)`: Makes a matrix full of zeros.
- `la_ones(r, c)`: Makes a matrix full of ones.
- `la_identity(n)`: Makes an identity matrix (ones on the diagonal, zeros elsewhere).
- `la_diag(v)`: Makes a matrix with the vector on its diagonal.
- `la_shape(A)`: Gives [rows, columns] of a matrix.
- `la_trace(A)`: Adds the numbers on the diagonal.
- `la_is_symmetric(A, tol)`: Says TRUE if the matrix is the same as its transpose. Numbers may differ by at most `tol`.
- `la_add(A, B)`: Adds two matrices.
- `la_sub(A, B)`: Subtracts matrix B from matrix A.
- `la_hadamard(A, B)`: Multiplies two matrices item by item.
- `la_scale(A, k)`: Multiplies every item of the matrix by k.
- `la_transpose(A)`: Swaps rows and columns.
- `la_mul(A, B)`: Multiplies two matrices.
- `la_mul_vec(A, v)`: Multiplies a matrix by a vector.
- `la_frobenius(A)`: Gives the Frobenius norm (square root of the sum of all squares).
- `la_det(A)`: Gives the determinant of a square matrix.
- `la_solve(A, b)`: Solves A x = b and gives x.
- `la_inverse(A)`: Gives the inverse of a matrix.
- `la_pow(A, n)`: Raises a matrix to a whole number power. A negative n uses the inverse.
- `la_rank(A)`: Gives the rank of the matrix (how many rows are independent).
- `la_rref(A)`: Gives the reduced row echelon form. Whole-number matrices are reduced exactly.
- `la_lstsq(A, b)`: Gives the x that makes `|A x - b|` smallest (A needs at least as many rows as columns).
- `la_eigh(A)`: Gives the eigenvalues and eigenvectors of a symmetric matrix (Jacobi method).
- `la_vadd(u, v)`: Adds two vectors.
- `la_vsub(u, v)`: Subtracts vector v from vector u.
- `la_vscale(v, k)`: Multiplies every item of the vector by k.
- `la_dot(u, v)`: Gives the dot product of two vectors.
- `la_cross(u, v)`: Gives the cross product of two 3-item vectors.
- `la_outer(u, v)`: Gives the outer product of two vectors (a matrix).
- `la_norm(v)`: Gives the length of a vector.
- `la_norm1(v)`: Gives the sum of the absolute values of a vector.
- `la_norm_inf(v)`: Gives the biggest absolute value in a vector.
- `la_normalize(v)`: Gives the vector made to have length 1.
- `la_angle(u, v)`: Gives the angle between two vectors in radians.
- `la_project(u, v)`: Gives the part of vector u that points along vector v.
