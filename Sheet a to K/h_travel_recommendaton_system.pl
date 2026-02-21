climate(warm).
climate(cool).

budget(high).
budget(low).
budget(medium).

activity(swimming).
activity(climbing).

destination(coxsbazar,warm,medium,swimming).
destination(sajek,cool,high,climbing).
destination(ramsagor,warm,low,swimming).

recommend(Place):-
	destination(Place,Climate,Budget,Activity),
	write(Place), write(' mathes : '),
	write(Climate), write(', '),
	write(Budget), write(', '),
	write(Activity),nl.

/*
Query:
	?- recommend(X).
	coxsbazar mathes : warm, medium, swimming
	X = coxsbazar ;
	sajek mathes : cool, high, climbing
	X = sajek ;
	ramsagor mathes : warm, low, swimming
	X = ramsagor.

	?- destination(X,warm,medium,swimming).
	X = coxsbazar.
*/