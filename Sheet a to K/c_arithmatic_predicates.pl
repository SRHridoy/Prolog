addition(X,Y,Z):- Z is X + Y.
substraction(X,Y,Z):- Z is X - Y.
multiply(X,Y,Z):- Z is X * Y.
division(X,Y,Z):- Z is X / Y.
remainder(X,Y,Z):- Z is mod(X, Y).
power(X,Y,Z):- Z is X^Y.
/*
Query:
	?- addition(5,5,Z).
	Z = 10.

	?- substraction(5,6,Z).
	Z = -1.

	?- multiply(5,5,Z).
	Z = 25.

	?- division(5,5,Z).
	Z = 1.

	?- remainder(5,5,Z).
	Z = 0.

	?- power(5,5,Z).
	Z = 3125.
*/
