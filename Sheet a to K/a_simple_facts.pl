/*
a. Define simple facts about relationships 
(e.g., family relations, food preferences)
 and write queries to test them.
*/

male(rafiq).
male(hridoy).
male(tasin).
male(umar).

female(rupa).
female(tanha).

parent(rafiq,hridoy).
parent(rafiq,rupa).
parent(rupa,tanha).
parent(rupa,tasin).
parent(hridoy,umar).

%FoodPreferences
likes(hridoy,nan).
likes(tasin,burger).
likes(rupa,biriyani).

/*
 Queries:
	?- parent(hridoy,X).
	X = umar.

	?- likes(hridoy,X).
	X = nan.

	?- female(X).
	X = rupa ;
	X = tanha.
*/