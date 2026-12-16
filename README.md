# Software_development_lab_task

COM4103 Software Development Portfolio

## Why code readability and maintainability matter

> Draft for review: check the examples against your own lab work and revise this explanation in your own words before submission. See the AI-use note below.

As someone who is still learning to code, I think readability matters because getting a program to run is only part of the job. I also need to be able to come back later and understand what I wrote. To me, readable code is code I can follow without having to guess what each variable or function does. Maintainability is about how easy it is to fix or change that code. Clear names, short functions and comments that explain why something is done can help with both.

In my [Week 4 weekdays exercise](Week%204/COM4103Week4Worksheet.py), I printed the days in two ways. The first used seven separate `print` statements, one for each position in the list. The second used `for day in weekdays`. I find the loop easier to read because it nearly says what it does in plain English. It also means that if the list changes, I do not have to add or remove a `print` statement myself. The first version is useful for learning how list positions work, but I would use the loop if I only needed to display the list.

My [Week 6 library program](Week%206/library_management.py) is a bigger example. The menu takes the user's choice, and functions like `insertBook` and `removeBookAt` do the work. Those names make it easier to find the right part of the program when something goes wrong. One detail I would explain in a comment is why the two position checks are different. If there are three books, I can insert at position `3` to put a new book at the end. I cannot remove position `3` because the existing books are at positions `0`, `1` and `2`. Without that explanation, it might look like the checks should be the same.

Code can be easy to follow and still get the wrong result, which is why testing matters. Ammann and Offutt (2016) explain how to choose inputs from groups that should behave differently. In my [Week 5 grade calculator](Week%205/Task.py), `39.9` should fail and `40.0` should pass. Testing both checks what happens just below the pass mark and exactly on it. Both worked, but typing letters instead of a mark caused a `ValueError`. A similar thing happened when letters were entered for a book position in Week 6. I would improve those parts by showing a clear message and asking for the number again instead of letting the program stop.

Bierig et al. (2021) describe comparing what a program actually does with what it is supposed to do. My [Week 7 bracket checker](Week%207/bracket_matching.py) accepted `([{}])` and rejected `([)]`, `)` and `(`. The rejected inputs check different problems: brackets closed in the wrong order, a closing bracket without an opening one, and an opening bracket left unclosed. If I moved that check into a function that returned `True` or `False`, I could test each case without going through the input prompt. That is how I see readability, maintainability and testing fitting together: I can understand the code, change one part of it, and check that it still works.

## Testing evidence

The checks below use the lab files at `29e490c`. To repeat them from the repository root, run `python evidence/check_labs.py` (or `py evidence/check_labs.py` on Windows). The runner uses only the Python standard library. It compares expected outcomes with observed output or values using normal, boundary and invalid-input cases.

**Result on Python 3.13.5: 17 checks passed; 2 exposed known gaps.** These are selected checks, not a coverage percentage or proof that every worksheet requirement is met. The brief's 70% refers to a marking band, not a test-coverage target.

| Lab | Expected and observed results | Outcome |
| --- | --- | --- |
| Week 3 (supplementary) | Division by zero printed an error; the birth-year prompt rejected text and `1899`, then accepted `1900`. | 2 passed |
| Week 4 | The indexed and loop-based versions both listed the same seven days in the same order. | 1 passed |
| Week 5 | An average of `39.9` gave `FAIL`; `40.0` gave `PASS`. A text mark was expected to be rejected without termination but raised `ValueError`. | 2 passed, 1 gap |
| Week 6 | Insertion at the list length succeeded; removal at the list length was rejected. Backing up, clearing and restoring recovered the original books. A text position was expected to be rejected without termination but raised `ValueError`. | 2 passed, 1 gap |
| Week 7 | The bracket checker accepted valid nesting and rejected three distinct invalid cases. The printer processed jobs 1–10 in first-in, first-out order. | 5 passed |
| Week 8 (challenge 8) | The exact minimum qualified and the processed values were `36`, `54` and `72`. An empty selection returned an empty summary and `101%` tax raised the expected `ValueError`. | 3 passed |
| Week 9 | The supplied data gave station booking totals of `2`, `2` and `1`, and Ali's cycling total was `5` hours. Two stations tied for the highest count; the script reports one. How to present a tie was not tested against a worksheet requirement. | 1 passed |
| Week 10 | Three incorrect login attempts counted down from two remaining to zero and ended in access denial. This verifies the retry behaviour only, not the security of the demonstration. | 1 passed |

The Week 5 and Week 6 follow-up is to catch conversion errors at the prompt and run the same tests with the retry behaviour in place. The lab programs were not changed for this evidence.

### Code and test output captures

These images were rendered with AI assistance from the actual source and test runner output. They are not PyCharm screenshots. The case IDs match the repeatable checks above.

![Week 4 weekday loop and Week 5 grade threshold with passing and invalid-input checks](evidence/weeks-4-5.png)

![Week 6 insertion and removal bounds with boundary, restore and invalid-input checks](evidence/week-6.png)

![Week 7 stack logic and Week 8 treasure input validation with results](evidence/weeks-7-8.png)

![Week 9 booking aggregation and Week 10 login retry logic with results](evidence/weeks-9-10.png)

## AI declaration

I used ChatGPT to help me understand the assessment requirements, explain programming concepts in simpler language and organise my ideas for the 500-word explanation. It also helped me improve the clarity of my writing and identify relevant academic references. I reviewed the suggestions and used them to support my understanding while working on my portfolio.

I also used Figma Make to polish the wording and organisation of this README. It helped generate an initial draft of the explanation, develop and run selected test checks, and render the labelled evidence images from the lab code and test output.

## References

Ammann, P., & Offutt, J. (2016). *Introduction to software testing* (2nd ed.). Cambridge University Press.

Bierig, R., Brown, S., Galván, E., & Timoney, J. (2021). *Essentials of software testing*. Cambridge University Press.

Figma. (n.d.). *Figma Make* [Generative AI tool]. https://www.figma.com/make/

OpenAI. (n.d.). *ChatGPT* [Large language model]. https://chatgpt.com/
