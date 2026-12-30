# Introduction to Git and GitHub

## Comparing simple and compound interest

Open [index.html](index.html) in a browser to compare two balances over time. The page works offline. The calculator uses an annual rate in percent, annual compounding, no fees and no additional contributions. It is a teaching example. The chart uses whole years and the command-line examples also accept fractional years.

For a principal of 1,000 at 5% over two years, simple interest earns 100.00. Annual compounding earns 102.50. The corresponding balances are 1,100.00 and 1,102.50.

- Simple interest earned is `principal × years × rate / 100`.
- The function `compound_interest(p, t, r)` returns the final balance `p × (1 + r / 100) ** t`. Subtract the principal to obtain the interest earned.

~~~sh
bash simple-interest.sh
python3 compound_interest.py
python3 -m unittest
~~~

_© 2023 XYZ, Inc._
