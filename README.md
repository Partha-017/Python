# Multiple-Choice Quiz System

A Python console quiz that asks multiple-choice questions one at a time, calculates the participant's score and percentage, and allows another attempt. Built for **Python Lab (CS 393)**, Dr. B. C. Roy Engineering College Durgapur.

## Features

- 10 Python multiple-choice questions, four options (A-D) each
- Questions shown one at a time; answers validated (A/B/C/D or 1-4, case-insensitive)
- Each response is compared with the correct answer, and the correct answer is shown after every question
- +4 marks for a correct answer; optional negative marking of -1 for a wrong answer (chosen at the start)
- Final score, number of correct and incorrect answers, and percentage (never below 0%)
- Result message based on the percentage
- Option to attempt the quiz again

## Result Messages

| Percentage | Message |
| --- | --- |
| 80 and above | Excellent |
| 60 - 79.99 | Good job |
| 40 - 59.99 | Average |
| Below 40 | Needs improvement |

## How to Run

Requires Python 3.8 or later. No external libraries are needed.

```
python mcq_quiz_system.py
```

To use your own questions, edit the `QUESTIONS` list at the top of the file (`answer` is the index 0-3 of the correct option). Marks can be changed with `MARKS_CORRECT` and `MARKS_WRONG`.
