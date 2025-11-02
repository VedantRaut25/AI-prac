parent(bob,alice).
parent(alice,carol).
parent(bob,dave).

grandparent(X,Z) :- parent(X,Y), parent(Y,Z).

% Example query: ?- grandparent(bob,Who).
% Should return Who = carol.
