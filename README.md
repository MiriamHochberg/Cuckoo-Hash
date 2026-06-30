# Cuckoo Hash

## About Cuckoo Hashing
A Cuckoo Hash table is a hash table that uses two hash tables and two hash functions to resolve 
collisions through "eviction" rather than chaining or probing. When a key's target slot is 
already occupied, the existing key is evicted and reinserted into its alternate location in the 
other table, potentially triggering a chain of evictions. This design guarantees O(1) search and 
delete, since a key can only ever be in one of two possible locations, while insertion is 
expected O(1) but can trigger a rebuild if a cycle of evictions occurs.

## What This Does
`CuckooHashMH.py` implements a Cuckoo Hash table from scratch, supporting:
- **Search** and **delete** — always O(1), since each key has only two possible locations
- **Insert** — expected O(1), using eviction-based insertion
- **Automatic cycle detection** — if 50 evictions occur in a row, the table rebuilds with new 
  hash functions to escape the cycle
- **Automatic resizing** — the table doubles in size once it reaches 50% load, to maintain 
  performance as more keys are added

Running the file directly executes a small set of "eyeball tests," inserting and printing sample 
key-value pairs to visually confirm the table behaves as expected.

## Testing
`test_cuckooHashMH.py` contains a comprehensive pytest suite, including:
- Exception handling tests for invalid sizes, keys, and data types
- Basic correctness tests for insert, search, and delete
- **Oracle-based validation**, comparing the Cuckoo Hash against a reference Python dictionary 
  to confirm matching behavior
- **Randomized stress testing**, running 10,000 randomized insert/delete/search operations and 
  verifying consistency against the oracle after every operation

## Resources
- `BitHash.py` from Professor Alan J. Broder
