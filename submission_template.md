# AI Code Review Assignment (Python)

## Candidate
- Name: Ahmed Zubairu
- Approximate time spent: 80 min

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
- Mathematical error — The function uses the total number of orders instead of counting only the non-cancelled ones. This makes the average too low whenever cancelled orders are included in the list.

- Division by zero — If orders is empty, len(orders) is 0, causing a ZeroDivisionError.

- Misleading return for all‑cancelled orders — When all orders are cancelled, the function returns 0.0, which could be misinterpreted as “the average order value is zero” rather than “there are no valid orders to average.”


### Edge cases & risks
- Orders with all cancelled statuses would cause division by zero in the original code.

- Negative amounts — Not handled; could represent refunds or data errors, depending on business rules.

- Input that is not a list or contains non-dict entries would fail without meaningful error messages.

- Status casing ("Cancelled" vs "cancelled") could lead to incorrect inclusion/exclusion.

### Code quality / design issues
- No input validation: Doesn't check if orders is a list or if orders are valid dicts

- No type hints or documentation: Hard to understand function contract

- Hardcoded "cancelled" used directly - should be a constant

- Financial precision: Using float division for monetary values can cause rounding errors

- No error handling: Lets Python exceptions bubble up with unclear messages



## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only non‑cancelled orders for the denominator.

- Return None (instead of 0.0) when there are no valid orders to average.

- Use Decimal for monetary arithmetic to avoid floating‑point precision issues.

- Validate inputs and fail with clear, actionable error messages.

- Add a constant for the cancelled‑status string, plus type hints and a descriptive docstring.



### Corrected code
See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

### Testing Considerations
Input validation: Empty order list, non-list input, orders that are not dictionaries. To ensure the function fails fast with clear errors and handles edge cases safely

Cancelled order handling: All cancelled orders, mixed cancelled and active orders, mixed-case status values. To verify cancelled orders are excluded from both the total and count

Data integrity: Orders missing status or amount keys, orders with negative or non-numeric amounts. To prevent silent failures and protect business logic from invalid monetary values

Precision and scale: Large lists with many orders, various decimal precisions. To ensure no floating-point precision errors occur with Decimal arithmetic

Return value correctness: Empty lists, all-cancelled orders should return None. To distinguish between "no valid orders" and "average is zero"

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
- It says “dividing by the number of orders” — that’s wrong; the original code divides by len(orders) (total orders), not the count of non‑cancelled orders.

- It claims the function “correctly excludes cancelled orders,” but cancelled orders are still counted in the denominator, so the average is incorrect.

- No mention of error‑handling gaps or edge cases.

### Rewritten explanation
- The function attempts to compute the average value of non‑cancelled orders, but it contains a logic bug: it divides the sum of non‑cancelled amounts by the total number of orders (including cancelled ones), which produces a lower average than intended. It also lacks input validation and error handling, so empty lists, missing keys, or malformed data will cause runtime exceptions. For production use, the function should count only non‑cancelled orders in the denominator, validate inputs, and handle edge cases such as all‑cancelled or empty order lists.

## 4) Final Judgment
- Decision:  Request Changes 
- Justification: The function has a fundamental mathematical bug (incorrect denominator) and no error handling, making it unreliable for real data. The issues are fixable, but the current version shouldn’t be deployed as‑is.
- Confidence & unknowns: I’m confident about the bugs I identified.
Unknowns:

Should negative amounts be allowed (for refunds)?

Is returning None for no valid orders acceptable, or should it return 0 or raise an exception?
---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
- The original AI-generated code did not validate the type of the input list. If emails is None or not a list, it would raise an unhandled exception.

- It only checked for the presence of '@' in a string, which allows many invalid email formats to pass.

### Edge cases & risks
- Non-string entries in the list (integers, None, objects) would either crash the function or be silently ignored.

- Leading/trailing whitespace in emails could produce false negatives.

- Case-sensitivity of email addresses was not handled .



### Code quality / design issues
- The function lacked a docstring explaining behavior, validation rules, or exceptions.

- String '@' used for validation instead of a proper regex.

- No type hints or constants were used, reducing readability and maintainability.
## 2) Proposed Fixes / Improvements
### Summary of changes
- Added type hints for input and output.

- Added strict type validation for the input list and for each element.

- Replaced simple '@' check with a precompiled regex for proper email validation.

- Trimmed whitespace and made validation case-insensitive.

- Added a clear docstring explaining the function, rules, and exceptions.

- Provided informative error messages referencing the index of invalid entries.

### Corrected code
See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`. 


### Testing Considerations
Type safety: Input is not a list; list contains non-string entries. To fail fast with a clear error rather than behaving unpredictably

Format correctness: Valid emails with dots, hyphens, underscores, numeric characters. To confirm they are legitimate email formats before accepting

Edge cases: Empty list, all invalid emails, whitespace variations, mixed-case emails. To ensure the function behaves as expected in those cases

Performance: Very large lists (regex compilation is precompiled, so this is efficient). To verify the function scales well with large datasets

Boundary conditions: Email addresses with uncommon but valid TLDs. To ensure the regex pattern correctly handles edge cases in email formats 

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- Oversimplified: ignores that type checking was missing.

- Doesn’t mention the validation rules or behavior on invalid types.

- Doesn’t mention case-insensitivity or whitespace handling.

### Rewritten explanation
- This function counts valid email addresses in a list with strict type checking and proper validation rules.

It ensures the input is a list and that each entry is a string.

Each email is trimmed and validated against a precompiled, case-insensitive regex.

Non-string entries raise a TypeError with the index of the offending item.

Empty lists or lists with no valid emails return 0.
This approach ensures correctness and predictable behavior, suitable for backend use where silent failures are unacceptable.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The original function lacks type validation, proper email format checking, and documentation.

Silent handling of invalid inputs can lead to incorrect metrics or downstream errors.

The corrected version should be implemented before approval.
- Confidence & unknowns: High confidence since behavior of corrected function is clear and predictable.

Unknowns: extremely rare or unconventional email formats not captured by regex, but this is acceptable for typical backend use.


---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- Incorrect averaging logic: The original implementation divides the sum of valid measurements by the total length of the input list, even though None values are intentionally ignored. This produces incorrect averages whenever missing values are present.

- Documentation–code mismatch: The explanation claims the function “safely handles mixed input types,” but the code raises an error for any non-numeric value (except None). This is misleading and incorrect.



### Edge cases & risks
- Empty list: Results in a division-by-zero error in the original implementation.

- All None values: Also leads to division by zero and undefined behavior.

- Numeric strings (e.g. "123"): Implicit conversion to float masks upstream data quality issues and can silently accept invalid input.

- Division by zero: Possible in the original implementation due to incorrect count handling; eliminated in the corrected version by explicitly checking the count of valid values.

### Code quality / design issues
- No input type validation is performed.

- The original explanation overstates correctness (“ensures an accurate average”) despite the flawed denominator logic.

- Variable naming (count = len(values)) obscures the true logic and contributes to the averaging bug.
- Lack of python documentation and error handling


## 2) Proposed Fixes / Improvements
### Summary of changes
- Validate that the input is a list before processing.

- Treat None explicitly as missing data and skip it.

- Enforce strict validation: only int and float values are accepted.

- Reject numeric strings to avoid hiding data quality issues.

- Count only valid numeric values when computing the average.

- Return None when no valid measurements exist instead of producing an invalid result.

- Add index-aware error messages for easier debugging.



### Corrected code
See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations
Core functionality: Valid numeric inputs, mixed int and float, inclusion of None. To verify the function correctly calculates averages while ignoring missing data

Edge cases: Empty list, list containing only None, single-element lists. To ensure the function handles boundary conditions and returns None when no valid measurements exist

Type validation: Non-list input, strings, objects, numeric strings in the list. To ensure strict validation and fail fast with clear error messages

Error reporting: Exceptions with index information for invalid entries. To provide actionable debugging information when validation fails

Correctness guarantees: Verifying that division by zero cannot occur. To ensure mathematical correctness and prevent runtime errors


## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation
- Incorrectly claims the function “ensures an accurate average” despite flawed denominator logic.

- States that mixed input types are handled safely, which is untrue.

- Does not describe failure cases or strict validation behavior.

### Rewritten explanation
- This function computes the average of numeric measurements while treating None values as missing data.
- It validates the input type and enforces strict numeric constraints, ensuring that only valid measurements contribute to both the sum and the count.
- Non-numeric values raise explicit errors to prevent silent data corruption.
- If no valid measurements are present, the function returns None instead of producing an invalid result.

## 4) Final Judgment
- Decision: Request Changes 
- Justification: The original implementation produces incorrect results and contains misleading documentation.

Proper input validation, strict aggregation logic, and clear documentation are required before approval.

The corrected version resolves these issues and clearly defines expected behavior.
- Confidence & unknowns: High confidence in the corrected logic and its failure modes.

Unknowns : Remaining unknowns relate only to specific requirements (e.g., whether numeric strings should ever be accepted), which should be clarified explicitly.
