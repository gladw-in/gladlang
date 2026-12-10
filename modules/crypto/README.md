# crypto

Hashing, HMAC and encryption on bytes (lists of numbers from 0 to 255). Most functions also accept text and change it to bytes (UTF-8) first.

## functions

- `crypto_text_to_bytes(text)`: Changes text to a list of bytes (UTF-8).
- `crypto_hex_encode(data)`: Changes bytes to hex text.
- `crypto_hex_decode(text)`: Changes hex text to bytes.
- `crypto_base64_encode(data, urlsafe)`: Changes bytes to Base64 text. Use urlsafe for the URL-safe kind.
- `crypto_base64_decode(text, urlsafe)`: Changes Base64 text to bytes. Use urlsafe for the URL-safe kind.
- `crypto_crc32(data)`: Gives the CRC32 check number of the data.
- `crypto_bytes_to_text(data)`: Changes bytes to text (UTF-8). It gives an error if the bytes are not valid UTF-8.
- `crypto_md5(data)`: Gives the MD5 hash of the data as hex text.
- `crypto_sha1(data)`: Gives the SHA-1 hash of the data as hex text.
- `crypto_sha224(data)`: Gives the SHA-224 hash of the data as hex text.
- `crypto_sha256(data)`: Gives the SHA-256 hash of the data as hex text.
- `crypto_sha384(data)`: Gives the SHA-384 hash of the data as hex text.
- `crypto_sha512(data)`: Gives the SHA-512 hash of the data as hex text.
- `crypto_digest(name, data)`: Gives the hash of the data as raw bytes. You choose the hash by name.
- `crypto_hmac(name, key, data)`: Gives the HMAC of the data with a key as hex text.
- `crypto_pbkdf2(name, password, salt, iterations, dklen)`: Makes a key from a password and a salt using PBKDF2. It repeats the work many times, so it is slow on purpose.
- `crypto_aes_encrypt_block(key, block)`: Encrypts one 16-byte block with AES.
- `crypto_aes_decrypt_block(key, block)`: Decrypts one 16-byte block with AES.
- `crypto_aes_cbc_encrypt(key, iv, data)`: Encrypts data with AES in CBC mode. It adds padding (PKCS#7).
- `crypto_aes_cbc_decrypt(key, iv, data)`: Decrypts data that was made by AES in CBC mode. It removes the padding.
- `crypto_aes_ctr(key, counter_block, data)`: Encrypts or decrypts with AES in CTR mode (the same call does both). The counter block goes up by one for each block.
- `crypto_chacha20(key, nonce, counter, data)`: Encrypts or decrypts data with ChaCha20 (the same call does both).
- `crypto_poly1305(key, data)`: Gives the Poly1305 tag of the data.
- `crypto_equal(a, b)`: Says TRUE if the two values are equal. For equal lengths, the time does not depend on where they differ.
- `crypto_aead_encrypt(key, nonce, plaintext, aad)`: Encrypts with ChaCha20-Poly1305. Gives the encrypted bytes plus a 16-byte tag to find changes.
- `crypto_aead_decrypt(key, nonce, sealed, aad)`: Decrypts with ChaCha20-Poly1305. It gives an error if the tag is wrong.
- `crypto_random_bytes(n)`: Gives n random bytes from a secure random generator.
- `crypto_random_key()`: Gives a new random key as 64 hex digits.
- `crypto_encrypt_bytes(key, data)`: Encrypts bytes with a key. The result is a 12-byte nonce, then the encrypted bytes, then a 16-byte tag. A new random nonce is used each time.
- `crypto_decrypt_bytes(key, blob)`: Decrypts bytes made by `crypto_encrypt_bytes`.
- `crypto_encrypt(key_hex, text)`: Encrypts text with a hex key and gives a Base64 token.
- `crypto_decrypt(key_hex, token)`: Decrypts a Base64 token with a hex key and gives the text.
- `crypto_derive_key(password, salt, iterations)`: Makes a key (hex text) from a password and a salt. It is slow on purpose.
- `crypto_hash_file(name, path)`: Gives the hex hash of a file. `name` is the hash: "md5", "sha1", "sha224", "sha256", "sha384" or "sha512". Needs file access, and the file must be under 10 MB.
- `crypto_fnv1a32(data)`: Gives the 32-bit FNV-1a hash of the data (fast, not safe for secrets).
- `crypto_fnv1a64(data)`: Gives the 64-bit FNV-1a hash of the data (fast, not safe for secrets).
- `crypto_adler32(data)`: Gives the Adler-32 check number of the data.
- `crypto_djb2(data)`: Gives the djb2 hash of the data (fast, not safe for secrets).
- `crypto_hash_value(value)`: Gives a 64-bit hash of any value (number, text, list or dictionary). Equal values give the same hash. It is not safe for secrets.
