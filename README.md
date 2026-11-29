# FPL20 – Eligible students with Pandas

Reads n student records (name marks attendance) into a DataFrame. A student is
eligible if marks >= 60 and attendance >= 75. Eligible students are sorted by
marks (descending), then by name (alphabetical) for ties. Prints the eligible
records and the count, or "No Eligible Students" if none qualify.

## How to run
    pip install -r ../requirements.txt
    python main.py < input1.txt

## Files
- main.py: solution
- input1.txt: mixed eligible/ineligible, includes cutoff values (60, 75)
- input2.txt: no eligible students
- input3.txt: tied marks (alphabetical tie-break)
- output1.txt, output2.txt, output3.txt: matching outputs
