# Titanic passenger report, standard library only

A small data project written to practise every part of the Kaggle Learn **Python** course: variables and arithmetic, functions, booleans and conditionals, lists, loops and list comprehensions, strings, dictionaries, and reading a data file.

No pandas, no numpy. The CSV is read with `csv.DictReader` and the report is built from plain Python, because the point is the language, not a library.

**Course:** [Python](https://www.kaggle.com/learn/python) on Kaggle Learn, completed 29 December 2026.
**Certificate:** [verify it](https://www.kaggle.com/learn/certification/youssefahmed8908/python) · [image](certificate/certificate.png)

## What it reports

- Passengers, survivors, and the overall survival rate
- Survival rate by sex, by passenger class, and by age band
- How many passengers are missing an age, and the age and fare spread
- Which passenger paid the highest fare
- Survival for passengers travelling with three or more relatives

## Files

| File | What it is |
| --- | --- |
| `analysis.py` | The whole program |
| `data/titanic.csv` | 891 passengers, the public Titanic training set |
| `run-output.txt` | The output of the run below |

## Run it

```bash
python3 analysis.py
```

## Output of the last run

```
passengers: 891
survived: 342 (38.4%)

survival by sex
  female    74.2%
  male      18.9%

survival by passenger class
  class 1   63.0%
  class 2   47.3%
  class 3   24.2%

survival by age band
  under 18   54.0%  (113 people)
  18-29      35.1%  (271 people)
  30-49      41.8%  (256 people)
  50+        36.5%  (74 people)
  unknown    29.4%  (177 people)

embarkation ports
  S: 644
  C: 168
  Q: 77
  unknown: 2

age
  known: 714 of 891
  mean: 29.7  min: 0  max: 80

fare
  mean: 32.20  max: 512.33
  highest fare: Ward, Miss. Anna (512.33)

travelling with three or more relatives: 91 (survival 34.1%)
```

## What the numbers say

Sex is the strongest split in the data: 74.2% of women survived against 18.9% of men. Class matters almost as much, and it moves the same way, 63.0% in first class down to 24.2% in third. Children under 18 did better than every adult band.

## Data

The Titanic training set, 891 rows and 12 columns. It is public and contains no personal data about anyone living.

## Interview question

**You wrote this with the standard library and no pandas. What did that cost you, and what did it teach that pandas would have hidden?**

It cost maybe forty lines of grouping and counting by hand. It taught what `groupby` actually does: a dictionary keyed by a tuple, then a pass over the values. With pandas the same report is three lines and the mechanics stay invisible, which is fine until a group-by returns a shape you did not expect and you have no model of what happened underneath.

## A second exercise: `csv_summary.py`

The Titanic report answers questions about one file. This one answers questions about any file: row count, and min, max and mean for every numeric column, with no pandas and no numpy.

```bash
python3 csv_summary.py data.csv
python3 -m unittest -v test_csv_summary.py    # 6 tests
```

Real run on a three-row file:

```
n,value
1,5
2,15
3,25

$ python3 csv_summary.py sample.csv
sample.csv: 3 rows, 2 columns
column   count           min           max          mean
n           3             1             3             2
value       3             5            25            15
```

The interesting decision is what counts as a number. An empty cell is skipped, not read as zero, and a text column is dropped instead of raising - a summary that silently turns blanks into zeros reports a mean nobody should trust.

## Interview question: `list` or `tuple`, and when do you choose one?

A list is a sequence you intend to change; a tuple is a record whose shape is fixed. Choose a tuple when the position carries meaning and the length is part of the contract (a coordinate, a `(name, score)` pair), because unpacking it is safe and it can be a dict key or a set member; choose a list when you will append, sort in place, or hand it to something that mutates. In this repository `summarise` returns dicts of dicts rather than tuples because the fields are named, and `top_n`-style pairs stay tuples because their order is the meaning.
