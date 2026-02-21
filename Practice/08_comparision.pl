%TeamSohor
run(munna,30).
run(shamim,40).
run(safin,60).

%TeamGram
run(radhe, 55).
run(arif,40).
run(tonmoy,44).


compare:-
write('Enter A Sohorer Player'),nl,
read(X),
run(X,Y),
write('Sohorer player er Score : '),
write(Y),nl,nl,

write('Enter A Gramer Player'),nl,
read(A),
run(A,B),
write('Gramer player er Score : '),
write(B),nl,nl,

(
Y>B ->
write('Sohorer Player boro');
Y<B ->
write('Gramer player boro');
Y =:= B ->
write('Draw We are Invincibles!')
),nl.