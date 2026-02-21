grade(Marks, 'A') :- Marks >= 80.
grade(Marks, 'B') :- Marks >= 60.
grade(Marks, 'C') :- Marks >= 40.
grade(_, 'Fail').

/*
Query:
	?- grade(12,X).
	X = 'Fail'.

	?- grade(99,X).
	X = 'A' ;
	X = 'B' ;
	X = 'C' ;
	X = 'Fail'.
*/