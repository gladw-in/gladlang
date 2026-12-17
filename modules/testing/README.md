# testing

Checks (assertions) and a small test runner. A failed check throws an "AssertionError", and the last argument `msg` is text that is shown first (use "" for no text).

## functions

- `test_fail(msg)`: Makes the test fail right now with your message.
- `test_assert(condition, msg)`: Passes if the condition is true. Fails if not.
- `test_assert_true(value, msg)`: Passes if the value counts as true.
- `test_assert_false(value, msg)`: Passes if the value counts as false.
- `test_assert_null(value, msg)`: Passes if the value is NULL.
- `test_assert_not_null(value, msg)`: Passes if the value is not NULL.
- `test_assert_equal(actual, expected, msg)`: Passes if the actual value equals the expected value.
- `test_assert_not_equal(a, b, msg)`: Passes if the two values are different.
- `test_assert_close(actual, expected, tolerance, msg)`: Passes if actual and expected are not more than `tolerance` apart.
- `test_assert_contains(whole, part, msg)`: Passes if the text contains the part, or the list has it as an item.
- `test_assert_length(value, n, msg)`: Passes if the value has the length n.
- `test_assert_type(value, type_name, msg)`: Passes if the value has the type with the given name.
- `test_assert_throws(fn, args)`: Calls fn with the list `args`. Passes if it gives an error, and gives back the error message.
- `test_assert_throws_with(fn, args, part)`: Passes if the function gives an error and the error message has the given text.
- `test_set_quiet(flag)`: Turns quiet mode on or off. TRUE hides the PASS lines.
- `test_reset()`: Sets all test counts back to zero.
- `test_stats()`: Gives the test counts: how many passed, how many failed and the list of failures.
- `test_run(name, fn)`: Runs one test function, prints PASS, FAIL or ERROR, and gives TRUE or FALSE.
- `test_summary()`: Prints how many tests passed and failed, and the names of the failed tests. Gives the number of failures.
- `test_run_all(tests)`: Runs every test in a dictionary (`name -> function`), then prints the summary.
- `test_finish()`: Prints the summary and ends the program. The exit code is 1 if something failed, 0 if not.
