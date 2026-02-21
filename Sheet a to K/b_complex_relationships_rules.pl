%facts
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

%Complex_Relationships_Rules
father(X,Y):-parent(X,Y),male(X).
mother(X,Y):-parent(X,Y),female(X).

grandfather(X,Z):-parent(X,Y),parent(Y,Z),male(X).
grandmother(X,Z):-parent(X,Y),parent(Y,Z),female(X).

sibling(X,Y):-parent(P,X),parent(P,Y),X\=Y.

% Backward-compatible alias (older typo)
gradfather(X,Z) :- grandfather(X,Z).

/*
Query : 
	?- father(hridoy,X).
	X = umar.

	?- grandfather(rafiq,X).
	Correct to: "gradfather(rafiq,X)"? yes
	X = umar ;
	X = tanha ;
	X = tasin.
*/