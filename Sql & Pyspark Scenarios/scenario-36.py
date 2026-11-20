CREATE TABLE numbers (
    id INT PRIMARY KEY
);

INSERT INTO numbers (id) VALUES 
(1), 
(2), 
(4), 
(5), 
(8), 
(9), 
(10);

select id1+1 as nums from numbers_1 where id1+1 not in (select id1 from numbers_1 ) and id1 < (select max(id1) from numbers_1)

or 

select * from (select explode(sequence(min(num), max(num))) as num from numbers) a left anti join numbers b on a.num  = b.num
