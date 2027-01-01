# A review of the multiplicity formulas

An independent AI reader used the [23-page edition](https://github.com/Killuazyt/grid-matching-complexes/tree/d8f3c691700a150c89e9e93c5b793abe48cbf57b/paper)
to derive the [first positive sum](report.md) and a first-return count.
The review assumes the displayed transitions and discusses the
interpretation of Question 20. The [second positive sum](../../proofs/finite-multiplicities.md)
uses a different expansion of the denominator.

~~~sh
make check-three-finite-review
~~~

[The reader's script](verify.py) compares a weighted state walk,
polynomial division, a finite sum and ten diagonal formulas.
[The second script](alternate.py) compares both sums with polynomial
division. Both use only the Python standard library. The target runs
through $n=180$ and $j=19$, including zero ranges and the artificial
constant term. We repeated both programs with Python 3.9.6 and 3.12.14.
The Newton coefficients printed by the first program also agreed
line by line with the two tables in the report. These are finite
cross-checks. Both formulas have proofs for arbitrary $n,j$.
