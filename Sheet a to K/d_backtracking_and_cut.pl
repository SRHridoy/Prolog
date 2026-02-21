/* 
Query:
	?- grade(82,X).
	X = 'A'.

	?- grade(20,X).
	X = 'F'.

	?- grade(40,X).
	X = 'C'.
*/

grade(Marks,'A'):-Marks >= 80,!.
grade(Marks,'B'):-Marks >= 60,!.
grade(Marks,'C'):-Marks >= 40,!.
grade(_,'F').

/*
১️.grade(Marks, 'A') :- Marks >= 80, !.

যদি Marks ৮০ বা তার বেশি হয়, তাহলে গ্রেড হবে 'A'।
! (cut operator) মানে — একবার এই শর্ত মিলে গেলে আর নিচেরগুলো চেক করবে না।

২️.grade(Marks, 'B') :- Marks >= 60, !.

যদি Marks ৬০ বা তার বেশি হয়, তাহলে 'B'।
এখানেও ! আছে, তাই মিললে এখানেই থেমে যাবে।

৩️. grade(Marks, 'C') :- Marks >= 40, !.

যদি Marks ৪০ বা তার বেশি হয়, তাহলে 'C'।

৪️. grade(_, 'Fail').

যদি উপরের কোন শর্তই না মিলে, তাহলে 'Fail'।
এখানে _ মানে যেকোনো মান (ignore variable)।
*/

