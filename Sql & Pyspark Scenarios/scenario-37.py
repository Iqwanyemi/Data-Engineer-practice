name max_card paid_card 
a 3 2
b 2 2 
c 3 1

output 
a 3
b 0 
c 2 
c 3

SELECT name,
       EXPLODE(
           CASE
               WHEN max_card = paid_card THEN ARRAY(0)
               ELSE SEQUENCE(paid_card + 1, max_card)
           END
       ) AS card
FROM card_details;

==================================
to generate number based on specific column:

SELECT name,
       EXPLODE(SEQUENCE(1, max_card)) AS card
FROM card_details;

Input
name	max_card
a	3
b	2
c	3

Output
name	card
a	1
a	2
a	3
b	1
b	2
c	1
c	2
c	3
