parent(homer, bart).
parent(homer, lisa).
parent(homer, maggie).
parent(marge, bart).
parent(marge, lisa).
parent(marge, maggie).
parent(abraham, homer).
parent(mona, homer).
female(marge).
female(lisa).
female(maggie).
female(mona).
male(homer).
male(bart).
male(abraham).

grandparent(X, Y) :- parent(X, Z), parent(Z, Y).

