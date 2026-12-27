% Contradiction rules over normalised requirement facts.
%
% req(Id, Subject, Action, Object, Modality, Condition, Quals, Quantity, Manner, Target, Only).
%   Quals is a sorted list of atoms; missing values are the atom none.
% limit(Id, Kind, Value).            numeric limit (max/min/exact)
% exclusive(A, B).                   two qualifier/quantity/manner values that cannot both hold
% neg_of(Q, NotQ).                   qualifier and its negation (editable / not_editable)
% conflict(A, B, Rule, Why) is the query; Python asks for all solutions.

:- discontiguous conflict/4.
:- dynamic req/11, limit/3, exclusive/2, neg_of/2, depends/3.

% the "frame" of a requirement: who does what to what, under which trigger
frame(Id, S, A, O, C) :- req(Id, S, A, O, _, C, _, _, _, _, _).

same_frame(X, Y) :- frame(X, S, A, O, C), frame(Y, S, A, O, C), X @< Y.

excl(P, Q) :- exclusive(P, Q) ; exclusive(Q, P).

% R1: same frame, one must and the other must not.
conflict(X, Y, modality_clash, [S, A, O]) :-
    same_frame(X, Y),
    req(X, S, A, O, MX, _, _, _, _, _, _), req(Y, S, A, O, MY, _, _, _, _, _, _),
    ( MX == must, MY == must_not ; MX == must_not, MY == must ).

% R2: same frame, a qualifier in one is the negation of a qualifier in the other (editable vs not editable).
conflict(X, Y, negated_qualifier, [Q, NQ]) :-
    same_frame(X, Y),
    req(X, _, _, _, _, _, QX, _, _, _, _), req(Y, _, _, _, _, _, QY, _, _, _, _),
    ( member(Q, QX), neg_of(Q, NQ), member(NQ, QY) ; member(Q, QY), neg_of(Q, NQ), member(NQ, QX) ).

% R3: same frame, mutually exclusive qualifier / quantity / manner values from the lexicon.
conflict(X, Y, exclusive_values, [VX, VY]) :-
    same_frame(X, Y),
    req(X, _, _, _, _, _, QX, NX, MX, _, _), req(Y, _, _, _, _, _, QY, NY, MY, _, _),
    member(VX, [NX, MX | QX]), member(VY, [NY, MY | QY]), excl(VX, VY).

% R4: same frame, otherwise differing specification: qualifier sets, quantity or manner differ
% (open-world fallback when the lexicon knows nothing about the values).
conflict(X, Y, different_spec, [Field, VX, VY]) :-
    same_frame(X, Y),
    req(X, _, _, _, M, _, QX, NX, MX, TX, _), req(Y, _, _, _, M, _, QY, NY, MY, TY, _),
    ( QX \== QY, Field = qualifiers, VX = QX, VY = QY
    ; QX == QY, NX \== NY, Field = quantity, VX = NX, VY = NY
    ; QX == QY, NX == NY, MX \== MY, Field = manner, VX = MX, VY = MY
    ; QX == QY, NX == NY, MX == MY, TX \== TY, Field = target, VX = TX, VY = TY ).

% R5: only X may do A on O, but another subject Y does it. "Only" must restrict WHO acts: when it restricts a
% number ("shall only execute one plan at a time") the quantity is set, and the rule does not apply.
conflict(X, Y, only_violation, [SX, SY, A, O]) :-
    req(X, SX, A, O, _, _, _, none, _, _, true),
    req(Y, SY, A, O, MY, _, _, _, _, _, _), SY \== SX, MY \== must_not, X \== Y.

% R6: numeric limits on the same frame that cannot both hold.
conflict(X, Y, numeric_limit, [KX, VX, KY, VY]) :-
    same_frame(X, Y), limit(X, KX, VX), limit(Y, KY, VY),
    bad_limits(KX, VX, KY, VY).
bad_limits(max, A, min, B) :- B > A.
bad_limits(min, A, max, B) :- A > B.
bad_limits(exact, A, exact, B) :- A =\= B.
bad_limits(exact, A, max, B) :- A > B.
bad_limits(max, A, exact, B) :- B > A.
bad_limits(exact, A, min, B) :- A < B.
bad_limits(min, A, exact, B) :- B < A.

% R7 (multi-hop): S must not depend on T, but a chain of positive "depends" facts connects them.
reach(A, B, [A, B]) :- depends(A, B, _).
reach(A, C, [A | P]) :- depends(A, B, _), A \== B, reach(B, C, P), \+ memberchk(A, P).
conflict(X, Y, forbidden_chain, Path) :-
    req(X, S, A, T, must_not, _, _, _, _, _, _), dep_verb(A),
    reach(S, T, Path), last_dep(Path, Y).
last_dep(Path, Y) :- append(_, [P, Q], Path), depends(P, Q, Y).
dep_verb(call). dep_verb(use). dep_verb(depend). dep_verb(send). dep_verb(forward). dep_verb(access).

all_conflicts(L) :- findall(c(X, Y, R, W), conflict(X, Y, R, W), L0), sort(L0, L).
