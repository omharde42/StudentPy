# Question 307: Why validate external input?

**Level:** Standard
**Topic:** Databases, APIs, Security, and Delivery

## Explanation

Use parameterized SQL, validate external input, set network timeouts, keep secrets out of source, and use safe standard-library tools for subprocesses, serialization, and paths.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/databases_apis_security/307_why_validate_external_input.py) contains this runnable example:

```python
import html
print(html.escape("<script>"))
```

**Output:**

```text
&lt;script&gt;
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
