# random

Random numbers that you can seed, so the same seed always gives the same numbers (it uses the Mersenne Twister). The `random_system_*` functions cannot be seeded.

## functions

- `random_seed(n)`: Starts the random generator with a seed, so results can repeat.
- `random_seed_auto()`: Starts the random generator with a seed made from the clock.
- `random_getstate()`: Gives a copy of the whole generator state. Give it to `random_setstate` later.
- `random_setstate(state)`: Puts back a saved generator state.
- `random_random()`: Gives a random float from 0 up to 1 (1 is not included).
- `random_gauss(mu, sigma)`: Gives a random number from a bell curve with mean mu and spread sigma.
- `random_getrandbits(k)`: Gives a random whole number with k random bits.
- `random_randbelow(n)`: Gives a random whole number from 0 up to n - 1.
- `random_randrange(start, stop, step)`: Gives a random whole number from start up to stop (not included), with a step.
- `random_randint(a, b)`: Gives a random whole number from a to b (b is included).
- `random_uniform(a, b)`: Gives a random float between a and b.
- `random_bool(p)`: Gives TRUE with chance p, and FALSE if not.
- `random_choice(seq)`: Picks one random item from a list or text.
- `random_shuffle(items)`: Mixes the items of a list in place (it changes the list).
- `random_shuffled(items)`: Gives a new list with the items mixed. The old list stays the same.
- `random_choices(seq, k, weights)`: Picks k items, and the same item can come again. `weights` is a list of numbers, or NULL for equal chances.
- `random_sample(seq, k)`: Picks k different items and gives them as a list.
- `random_normalvariate(mu, sigma)`: Gives a random number from a bell curve.
- `random_expovariate(lambd)`: Gives a random number from an exponential distribution.
- `random_triangular(low, high, mode)`: Gives a random number between low and high from a triangle shape. `mode` is the most likely number (NULL means the middle).
- `random_randbytes(n)`: Gives n random bytes. The same seed gives the same bytes.
- `random_paretovariate(alpha)`: Gives a random number from a Pareto distribution. alpha is the shape.
- `random_weibullvariate(alpha, beta)`: Gives a random number from a Weibull distribution. alpha is the scale and beta is the shape.
- `random_system_random()`: Gives a random float from 0 to 1 using the system (not seeded).
- `random_system_randint(a, b)`: Gives a random whole number from a to b using the system (not seeded).
- `random_system_choice(seq)`: Picks one random item using the system (not seeded).
