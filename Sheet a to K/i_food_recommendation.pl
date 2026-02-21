dish(salad,vegan,indian).
dish(chicken,nonveg,indian).

dish(beef,nonveg,bengali).
dish(salad,vegan,bengali).

recommend_dis(Dish,Diet,Cuisine):-
	dish(Dish, Diet,Cuisine).

% Alias for a clearer name used in many queries
recommend_dish(Dish, Diet, Cuisine) :- recommend_dis(Dish, Diet, Cuisine).
	
/*
Query: 
	?- recommend_dish(X,nonveg,indian).
	Correct to: "recommend_dis(X,nonveg,indian)"? yes
	X = chicken ;
	false.

	?- recommend_dish(X,nonveg,bengali).
	Correct to: "recommend_dis(X,nonveg,bengali)"? yes
	X = beef.

	?- recommend_dish(salad,veg,X).
	Correct to: "recommend_dis(salad,veg,X)"? yes
	false.

	?- recommend_dish(salad,vegan,X).
	Correct to: "recommend_dis(salad,vegan,X)"? yes
	X = indian ;
	X = bengali.

	?- recommend_dish(salad,X,Y).
	Correct to: "recommend_dis(salad,X,Y)"? yes
	X = vegan,
	Y = indian ;
	X = vegan,
	Y = bengali.
*/