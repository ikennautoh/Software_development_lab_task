# Software_development_lab_task

COM4103 Software Development Portfolio

## Why code readability and maintainability matter

Readable code lets another developer understand what a program does and why without tracing every action by hand. Maintainable code lets that developer change one requirement without unexpectedly breaking another. The two qualities reinforce each other: when names and structure make the intended behaviour clear, it is easier to locate a defect, make a focused change and check whether the rest still works. Comments are most useful when they explain a choice or assumption rather than repeat an instruction that Python already expresses clearly.

The [Week 4 weekdays exercise](Week%204/COM4103Week4Worksheet.py) shows how a small structural change reduces maintenance. The first version contains seven indexed `print` statements, whereas the second uses `for day in weekdays`. The loop reads as an instruction to print each day in the list. If the list changes, the loop follows the data automatically, while a fixed set of indexes may omit an item or refer to one that no longer exists. Both versions help demonstrate indexing and iteration, but the loop is easier to maintain when the collection can change.

The [Week 6 library program](Week%206/library_management.py) separates menu input from operations such as `insertBook`, `removeBookAt` and `backupBooks`. Their names describe the action without requiring the reader to examine the list methods. Insertion accepts an index equal to the list length because this appends an item; removal requires the index to be strictly smaller because an existing item must occupy that position. The two different comparisons are intentional. A short comment explaining this distinction would prevent someone from making the checks identical during a refactor. The functions are easier to exercise independently because the list is passed explicitly, although they still print messages directly. Returning a result instead would let the menu control wording and would make function tests less dependent on output text.

Testing helps establish that readable logic actually produces the intended behaviour. Ammann and Offutt (2016) describe input space partitioning: choosing representative inputs from groups expected to behave differently. In the [Week 5 grade calculator](Week%205/Task.py), averages of 39.9 and 40.0 test both sides of the pass decision, including equality at the threshold. The program handled both correctly, but a text mark caused an unhandled `ValueError`. The Week 6 position prompt exposed a similar problem. These results suggest isolating number parsing from the calculations and retrying invalid input rather than terminating the session.

Bierig et al. (2021) discuss testing as a systematic activity that compares observed behaviour with expected results. In [Week 7](Week%207/bracket_matching.py), `([{}])` was accepted, while `([)]`, `)` and `(` were rejected. Each invalid case checks something different: mismatched nesting, a closing bracket with no opener, or an opening bracket left on the stack. Extracting the bracket logic into a function that returns a Boolean would allow those cases to be checked without simulating keyboard input. Together, clear names, focused functions and repeatable checks give the next developer a way to understand what must stay the same and to verify it after a change.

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

The images below show numbered excerpts from the actual source and results from `python evidence/check_labs.py`. They were rendered with AI assistance, not captured in PyCharm. **PASS** means the observed result matched the expected behaviour. **GAP** highlights an input the program did not handle as expected. Select an image to open it at full size.

**Week 3 — Handling invalid input**

![Week 3 handles division by zero and asks again after invalid birth-year entries](evidence/week-3.png)

**Weeks 4–5 — List output and the pass threshold**

![Week 4 weekday loop and Week 5 grade threshold with passing and invalid-input checks](evidence/weeks-4-5.png)

**Week 6 — List boundaries and backup recovery**

![Week 6 insertion and removal bounds with boundary, restore and invalid-input checks](evidence/week-6.png)

**Weeks 7–8 — Stacks, queues and treasure calculations**

![Week 7 stack logic and Week 8 treasure input validation with results](evidence/weeks-7-8.png)

**Weeks 9–10 — Booking totals and login retries**

![Week 9 booking aggregation and Week 10 login retry logic with results](evidence/weeks-9-10.png)

## AI declaration

I used ChatGPT to help me understand the assessment requirements, explain programming concepts in simpler language and organise my ideas for the 500-word explanation. It also helped me improve the clarity of my writing and identify relevant academic references. I reviewed the suggestions and used them to support my understanding while working on my portfolio.

I also used Figma Make to polish the wording and organisation of this README. It helped generate an initial draft of the explanation, develop and run selected test checks, and render the labelled evidence images from the lab code and test output.

## References

Ammann, P., & Offutt, J. (2016). *Introduction to software testing* (2nd ed.). Cambridge University Press.

Bierig, R., Brown, S., Galván, E., & Timoney, J. (2021). *Essentials of software testing*. Cambridge University Press.

Figma. (n.d.). *Figma Make* [Generative AI tool]. https://www.figma.com/make/

OpenAI. (n.d.). *ChatGPT* [Large language model]. https://chatgpt.com/
