animal(dog).
animal(cat).
animal(snake).
animal(hilsa).
animal(crow).

legs(dog, 4).
legs(cat, 4).
legs(snake, 0).
legs(hilsa, 0).
legs(crow, 2).

can_fly(crow).


lays_eggs(snake).
lays_eggs(hilsa).
lays_eggs(crow).

habitat(dog, land).
habitat(cat, land).
habitat(snake, land).
habitat(hilsa, water).
habitat(crow, air).



mammal(X) :-
    legs(X, 4),
    habitat(X, land).

reptile(X) :-
    legs(X, 0),
    habitat(X, land).

fish(X) :-
	legs(X,0),
    habitat(X, water).

bird(X) :-
	legs(X,2),
    can_fly(X).


classify(X, mammal) :- mammal(X).
classify(X, reptile) :- reptile(X).
classify(X, fish) :- fish(X).
classify(X, bird) :- bird(X).

/*
Query:
	?- classify(dog,X).
	X = mammal .

	?- classify(X,mammal).
	X = dog ;
	X = cat.

	?- bird(X).
	X = crow.

	?- bird(X),legs(X,Y).
	X = crow,
	Y = 2.
*/