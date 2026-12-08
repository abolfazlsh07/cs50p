# CS50P

Rebuilt solutions for the standard exercises represented in this repository.
The custom final project is intentionally left untouched.

Install the exercise dependencies and run the test suite with:

```powershell
python -m pip install -r requirements.txt
python -m pytest
```

Run an exercise from its directory with `python <file>.py`. Scripts that need
input files or images expect those files in the current working directory.

Sample data and original illustrative images are included for the `pizza`,
`scourgify`, `shirt`, and `shirtificate` exercises. For example:

```powershell
cd pizza
python pizza.py regular.csv
cd ..\scourgify
python scourgify.py before.csv after.csv
cd ..\shirt
python shirt.py before1.jpg after1.jpg
cd ..\shirtificate
python shirtificate.py "CS50 Student"
```
