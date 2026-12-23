# Day 8
## Task 1
The seed is a small string of letters that act as the starting point for the string extension algorithm. The algorithm lets you generate a much longer string of letters from the seed. The parameters tell you which letters in the much longer string are the actual password.

The algorithm extends the seed into a much longer string over a series of steps. Each step takes the string from the previous step as input and produces a new, longer string. (On step 1, there is no previous step, and so its input is the seed.)

On each step N (starting with N=1), find the N letters that start from the Nth letter in the string, and copy those letters in the reverse order to the end of the string.

First, use the algorithm to extend the seed until it is long enough to contain the password. Once the string is long enough to contain the password, it can be read from the string based on the "Password start" and "Password length" parameters.

What is the password?

## Task 2
You need to add 100000000000000 to the "Password start" value.

Add 100000000000000 to your password start. What is the new password?

