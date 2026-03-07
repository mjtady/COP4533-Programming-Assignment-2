# Eviction Policies
## Generate Random Test Files
To generate sample example.in and example.out files run the command in terminal

python generator.py

This will populate the data/ folder with a new example.in and example.out to compare results with for main.py

## How To Run Program
To replicate the output in example.out, run the python file in terminal using the command

python src/main.py

The file name "example.in" is already registered in the main function, so there's no neccessary additional arguments.

# QUESTION ANSWERS
## Q1

| Input File | k | m | FIFO | LRU | OPTFF |
| :--- | :--- | :--- | :--- | :--- | :--- |
| File 1 | 3 | 50 | 38 | 37 | 27 |
| File 2 | 6 | 50 | 28 | 24 | 16 |
| File 3 | 10 | 50 | 12 | 13 | 11 |

OPTFF has the fewest misses as it minimizes evictions based on future knowledge

In most cases, LRU performs higher than FIFO as LRU prioritizes items that were used recently while FIFO evicts based on arrival rather than usage.

## Q2
Consider the randomly generated example file using generator.py, where k = 3, m = 20, and the maximum number of a request is 5. This sequence was chosen as a small range of IDs forces the algorithm to make eviction decisions with values closer in range to each other, as reaccesses occur more frequently.

5 3 4 5 2 5 1 2 2 2 1 2 4 1 2 3 2 4 1 2

In this sequence, the miss count for OPTFF is 7, whereas for LRU is 10. This is because OPTFF uses future knowledge to make decisions on which items to evict. In the earliest sequence, OPTFF notices the recent use of item 5, meaning item 5 will not be used any time soon. Thus it evicts either 3 or 4 rather than 5 when necessary to keep the most soon to be needed items in the cache.

In comparison, LRU incurs 10 misses because it relies on past behavior, “least recently used” items. LRU evicts items that will need to be used solely because they aren’t the most “recent.”

## Q3
Pf. 
Suppose an offline algorithm A agrees with OPTFF at request j, but changes at request j + 1.
At request j + 1, OPTFF will evict an item that is requested farthest in the future while A just evicts an item. Let these items be called n and m respectively. 
A’ satisfies invariant after requests j + 1
The need for n is further in the future than the need for m. A would miss on n before A’ will miss on m. A’ can evict m if it needs n to sync with A
Because A’ will never incur more misses than A, this can be repeated for every point of divergence 
Thus, no algorithm can perform better than OPTFF

