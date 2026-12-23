# Day 9
## Task 1
The mainboard uses an unusual design; everything is aligned to a grid. Each position on the grid contains one of the following tiles:

- \# is an obstruction; no traces can pass through this tile.
- . is a damaged trace. A trace clearly was supposed to be here, but you can't tell what shape it needs to be.
- | is a vertical trace. It connects to the tiles above and below it.
- \- is a horizontal trace. It connects to its left and right.
- The last four types of tiles are all corner-shaped traces:
    - F connects to the tile below it and the tile to the right.
    - 7 connects to the tile below it and the tile to the left.
    - L connects to the tile above it and the tile to the right.
    - J connects to the tile above it and the tile to the left.

Every tile on this side of the mainboard is supposed to be either an obstruction or a trace; you just need to figure out what the damaged traces are supposed to be.

Each trace requires a different number of microseconds to print:

- | takes 2 microseconds to print.
- \- takes 3 microseconds to print.
- F takes 5 microseconds to print.
- 7 takes 7 microseconds to print.
- L takes 11 microseconds to print.
- J takes 13 microseconds to print.

However, these are only the base print times; to find the actual print time of a tile, you need to multiply the base print time by the tile's position factor. The position factor starts at 1; it goes up by 1 for each tile between this tile and the top edge of the board, and it goes up by 1000 for each tile between this tile and the left edge of the board.

How many microseconds would it take to print a partially-repaired mainboard with as many traces as you can deduce?

## Task 2
After some careful scrutiny, you determine that the machine will only function if every trace on the board forms a single connected circuit.

Figure out how to fully repair every damaged trace in the soft serve machine's mainboard. How many microseconds would it take to print?