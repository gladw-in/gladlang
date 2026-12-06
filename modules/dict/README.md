# dict

Helpers for dictionaries. Most functions give back a new dictionary, and only the ones that say "It changes the dictionary" change the one you give them.

## functions

- `dict_has(d, key)`: Says TRUE if the dictionary has the key.
- `dict_get(d, key, default)`: Gives the value for the key, or the default if the key is missing.
- `dict_keys(d)`: Gives the list of keys.
- `dict_values(d)`: Gives the list of values.
- `dict_items(d)`: Gives a list of [key, value] pairs.
- `dict_get_path(d, path, default)`: Gets a value deep inside nested dictionaries by following a list of keys. Gives the default if the path is missing.
- `dict_equal(a, b)`: Says TRUE if two dictionaries have the same keys and values.
- `dict_from_items(items)`: Makes a dictionary from a list of [key, value] pairs.
- `dict_from_keys(keys, value)`: Makes a dictionary where every key gets the same value.
- `dict_zip(keys, values)`: Makes a dictionary from a list of keys and a list of values.
- `dict_copy(d)`: Makes a shallow copy of a dictionary.
- `dict_deep_copy(value)`: Makes a full copy. Lists and dictionaries inside are copied too.
- `dict_merge(a, b)`: Makes a new dictionary with the keys of both. Values from b win.
- `dict_merge_deep(a, b)`: Merges two dictionaries. Dictionaries inside are merged too.
- `dict_invert(d)`: Swaps keys and values. The values must be text or numbers.
- `dict_pick(d, keys)`: Makes a new dictionary with only the entries whose key is in `keys`.
- `dict_omit(d, keys)`: Makes a new dictionary with every entry except the ones whose key is in `keys`.
- `dict_filter(fn, d)`: Keeps only the entries where the function says TRUE.
- `dict_map_values(fn, d)`: Makes a new dictionary where each value is changed by the function.
- `dict_map_keys(fn, d)`: Makes a new dictionary where each key is changed by the function.
- `dict_sort_keys(d)`: Gives the same entries ordered by key. All keys must be text, or all must be numbers.
- `dict_set_default(d, key, default)`: Adds the key with the default value if the key is missing. Gives back the value. It changes the dictionary.
- `dict_remove(d, key, default)`: Removes a key and gives back its value, or the default if it was missing. It changes the dictionary.
- `dict_update(d, other)`: Puts all entries of the other dictionary into this one. It changes the dictionary.
- `dict_set_path(d, path, value)`: Sets a value deep inside nested dictionaries by following a list of keys. It changes the dictionary.
