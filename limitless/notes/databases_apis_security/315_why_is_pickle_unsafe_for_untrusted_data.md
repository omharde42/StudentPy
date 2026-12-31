# Question 315: Why is pickle unsafe for untrusted data?

**Level:** Important
**Topic:** Databases, APIs, Security, and Delivery

## Explanation

Use parameterized SQL, validate external input, set network timeouts, keep secrets out of source, and use safe standard-library tools for subprocesses, serialization, and paths.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/databases_apis_security/315_why_is_pickle_unsafe_for_untrusted_data.py) contains this runnable example:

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
