# Day 4
## Task 1
Each line of text in the list represents a single barcode. Barcodes consist of an ordered list of any of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).

However, none of the barcodes are in good condition, and parts of the barcodes can't be read at all; whenever a color can't be determined, a question mark (?) is given instead.

Strangely, the barcode printer charges money per instruction and not based on the length of the barcode being printed. Each instruction consists of a single color, and once you push "print", it will repeat that list of instructions until it has produced a barcode of the desired length. (Once a barcode is printed, the printer's memory is cleared automatically, so you can't reuse instructions between barcodes.)

So, to produce the barcode rgbrgbrgbr, you could provide the printer with the instructions rgbrgbrgbr, but that would be more expensive than necessary. Instead, you'll need to give it the shortest sequence of instructions possible. If you provide the printer with merely rgb, then it will repeat that sequence until the correct length is reached, producing exactly the desired output of rgbrgbrgbr (the final gb or any future rgbs are cut off automatically). So, the fewest instructions you could give the barcode printer to produce rgbrgbrgbr is 3.

The next barcode, ?rv, contains an illegible color. These colors probably weren't important anyway, so you can have the barcode printer produce any color you like in those positions. So, while instructions like orv would cause the barcode to produce output matching the two known colors in the correct positions, you can be more efficient; the instructions vr would cost only 2 and produce the barcode vrv (cutting off the next rvrvrvr...), matching all of the known colors in the barcode you're trying to replace.

Figure out the fewest number of instructions required to reprint each barcode in the list. What is the total number of required instructions?

## Task 2
That document they gave you wasn't a list of barcodes - it was one barcode. They aren't sure how all the random newlines got in there.

Start by removing all of the newlines in your document; this will leave you with the actual, very long barcode that needs reprinting.

What is the fewest number of instructions required to reprint the single giant barcode?
