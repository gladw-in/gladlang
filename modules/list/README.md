# list

Helpers for lists. None of them change the list you give them.

## functions

- `list_copy(l)`: Makes a copy of the list.
- `list_map(fn, l)`: Makes a new list by running the function on every item.
- `list_filter(fn, l)`: Keeps only the items where the function says TRUE.
- `list_reduce(fn, l, start)`: Runs fn(total, item) for every item, starting from `start`, and gives the final total.
- `list_for_all(fn, l)`: Says TRUE if the function is TRUE for every item.
- `list_for_any(fn, l)`: Says TRUE if the function is TRUE for at least one item.
- `list_find_index(fn, l)`: Gives the place of the first item where the function says TRUE, or -1.
- `list_find(fn, l)`: Gives the first item where the function says TRUE, or NULL.
- `list_partition(fn, l)`: Splits the list in two: items where the function is TRUE and items where it is FALSE.
- `list_group_by(l, keyfn)`: Groups the items into a dictionary by the key the function gives.
- `list_take_while(fn, l)`: Takes items from the start as long as the function says TRUE.
- `list_drop_while(fn, l)`: Skips items from the start as long as the function says TRUE, then gives the rest.
- `list_sort(l)`: Gives a new list sorted from small to big.
- `list_sort_desc(l)`: Gives a new list sorted from big to small.
- `list_sort_by(l, keyfn)`: Gives a new list sorted by the key that the function gives for each item.
- `list_sort_with(l, cmp)`: Gives a new list sorted using your own compare function.
- `list_is_sorted(l)`: Says TRUE if the list is already sorted from small to big.
- `list_binary_search(sorted_l, x)`: Gives the first place of x in a list that is sorted from small to big, or -1.
- `list_reverse(l)`: Gives a new list in the opposite order.
- `list_unique(l)`: Gives a new list without repeated items.
- `list_compact(l)`: Gives a new list without NULL items.
- `list_flatten(l)`: Turns a list of lists into one flat list (all levels).
- `list_flatten_depth(l, depth)`: Turns a list of lists into a flatter list, but only goes down the given number of levels.
- `list_chunk(l, size)`: Cuts the list into smaller lists of the given size.
- `list_sliding(l, size)`: Gives every group of `size` items that are next to each other.
- `list_rotate(l, k)`: Moves k items from the front to the back (a negative k goes the other way).
- `list_zip(a, b)`: Makes pairs of items from two lists. It stops at the shorter list.
- `list_unzip(pairs)`: Turns [[a, b], [c, d]] into [[a, c], [b, d]].
- `list_enumerate(l)`: Gives [[0, first], [1, second], ...]: each item with its place.
- `list_transpose(rows)`: Swaps rows and columns of a list of lists. All rows must have the same length.
- `list_range(start, stop, step)`: Makes a list of numbers from start up to (not including) stop.
- `list_repeat(x, n)`: Makes a list with the item x repeated n times.
- `list_take(l, n)`: Gives the first n items.
- `list_index_of(l, x)`: Gives the place of the first item equal to x, or -1.
- `list_contains(l, x)`: Says TRUE if the list has the item x.
- `list_drop(l, n)`: Gives the list without the first n items.
- `list_remove_at(l, index)`: Gives a new list without the item at that place.
- `list_without(l, x)`: Gives a new list without the items equal to x.
- `list_accumulate(l)`: Gives the running totals of a list.
- `list_count(l, x)`: Counts how many times x is in the list.
- `list_sum(l)`: Adds all numbers in the list.
- `list_min(l)`: Gives the smallest item.
- `list_max(l)`: Gives the biggest item.
- `list_min_by(l, keyfn)`: Gives the item with the smallest key from the function. If two are the same, the first one wins.
- `list_max_by(l, keyfn)`: Gives the item with the biggest key from the function. If two are the same, the first one wins.
- `list_union(a, b)`: Gives the items that are in a or b, without repeats.
- `list_intersection(a, b)`: Gives the items that are in both a and b.
- `list_difference(a, b)`: Gives the items that are in a but not in b.
