sentence --> noun_phrase, verb_phrase.

noun_phrase --> determiner, noun.
verb_phrase --> verb, noun_phrase.

determiner --> [a]|[an]|[the].
noun --> [boy] |[girl]|[apple].
verb --> [eats] | [likes].

/*
Query:
	?- phrase(sentence,[the,girl,likes,a,boy]).
	true .

	?- phrase(sentence,[the,boy,eats,an,apple]).
	true .

	?- phrase(sentence,[the,boy,an,eats]).
	false.
*/