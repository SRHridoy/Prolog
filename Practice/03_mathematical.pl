
/*
Practice 03: Mathematical / Arithmetic basics

Prolog এ arithmetic করতে হলে সাধারণত `is/2` ব্যবহার করা হয়।

Examples (Queries):
	?- X is 5+7.
	X = 12.

	?- X is 5-2.
	X = 3.

	?- A is 5*3.
	A = 15.

	?- B is 10/2.
	B = 5.

	?- P is 2^3.
	P = 8.

	?- Mul is 6+5+1.
	Mul = 12.

নোট: ফাইলের ভিতরে bare goal (যেমন `X is 5+7.`) লিখলে consult করার সময় সমস্যা হতে পারে,
তাই এগুলোকে query হিসেবে comment এ রাখা হয়েছে।
*/

add_example(Z) :- Z is 5 + 7.
sub_example(Z) :- Z is 5 - 2.
mul_example(Z) :- Z is 5 * 3.
div_example(Z) :- Z is 10 / 2.
pow_example(Z) :- Z is 2 ^ 3.
sum_example(Z) :- Z is 6 + 5 + 1.
