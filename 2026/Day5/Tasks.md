# Day 5
## Task 1
Fancy microwaves are similar to normal microwaves. They have a screen which can display digits, and they have buttons that let you input the cook time. However, one important difference is that fancy microwaves have unusual buttons (for optimized product experience ergonomics, apparently).

The screen initially displays the value 0. The available buttons (your puzzle input) might be any of the following, where A and B are placeholders for numbers:

[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
Rather than call you every time they want to cook something in the microwave, the Elves would like to know every number that they can reach with at most three button presses (starting from the screen displaying 0).


## Task 2
Sometimes, when their code is compiling, the Elves have time for more than three button presses. They'd like to know every number they can make using the buttons on the fancy microwave.

Of course, even fancy microwaves have limits, regardless of what the fancy salespeople want you to believe. In this case, the fancy microwave's screen can only display at most four digits. As a safety feature, if a button would cause the value displayed by the screen to exceed four digits, that button instead does nothing.


