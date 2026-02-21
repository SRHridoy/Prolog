fibonacchi(0,0).
fibonacchi(1,1).
fibonacchi(N,F):-
	N>1,
	N1 is N-1,
	N2 is N-2,
	fibonacchi(N1,F1),
	fibonacchi(N2,F2),
	F is F1 + F2.
	
/*
Query:
	?- fibonacchi(5,X).
	X = 5 .

	?- fibonacchi(10,X).
	X = 55 .
*/