male(rafiq).
male(hridoy).
male(tasin).
male(umar).
female(rupa).
female(tanha).
parent(rafiq,rupa).
parent(rafiq,hridoy).
parent(hridoy,umar).
parent(rupa,tanha).
parent(rupa,tasin).

father(X,Y):-parent(X,Y),male(X).
mother(X,Y):-parent(X,Y),female(X).

sibling(X,Y):-parent(Z,X),parent(Z,Y),X\=Y.

brother(X,Y):-sibling(X,Y),male(X).
sister(X,Y):-sibling(X,Y),female(X).

grandfather(X,Z):-parent(X,Y),parent(Y,Z),male(X).
grandmother(X,Z):-parent(X,Y),parent(Y,Z),female(X).
