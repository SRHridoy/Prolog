factorial(0,1).
factorial(N,F):-
	N>0,
	N1 is N - 1,
	factorial(N1,F1),
	F is N * F1.
	
/*
Query: 
	?- factorial(5,X).
	X = 120 ;
	false.

	?- factorial(10,X).
	X = 3628800 .

	?- factorial(6,X).
	X = 720 .
*/