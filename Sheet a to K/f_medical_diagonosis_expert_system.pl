symptom(fever).
symptom(cough).
symptom(headache).
symptom(sneezing).

disease(flu):-
	symptom(fever),
	symptom(cough),
	symptom(headache).
	
disease(cold):-
	symptom(cough),
	symptom(sneezing).
	
treatment(flu,'Take rest and paracetamol').
treatment(cold,'Drink warm water and eat Vicks').

/*
Query:
	?- symptom(fever).
	true.

	?- disease(X),treatment(X,Y).
	X = flu,
	Y = 'Take rest and paracetamol' ;
	X = cold,
	Y = 'Drink warm water and eat Vicks'.

	?- disease(X).
	X = flu ;
	X = cold
*/