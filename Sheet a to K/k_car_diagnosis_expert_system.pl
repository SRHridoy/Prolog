
symptom(engine_not_start).
symptom(lights_dim).
symptom(unusual_noises).


problem(dead_battery) :-
    symptom(engine_not_start),
    symptom(lights_dim).

problem(flat_tire) :-
    symptom(unusual_noises).
   

problem(engine_trouble) :-
    symptom(engine_not_start),
    symptom(unusual_noises).


solution(dead_battery, 'Recharge or replace battery').
solution(flat_tire, 'Replace tire').
solution(engine_trouble, 'Check engine at workshop').

/*

Query:
	?- problem(X),solution(X,Y).
	X = dead_battery,
	Y = 'Recharge or replace battery' ;
	X = flat_tire,
	Y = 'Replace tire' ;
	X = engine_trouble,
	Y = 'Check engine at workshop'.

*/