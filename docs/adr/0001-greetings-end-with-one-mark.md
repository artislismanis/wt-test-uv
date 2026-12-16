# Greetings end with exactly one exclamation mark
Paths: src/wt_test_uv/__init__.py
Context: greet and shout grew different styles, and tests broke when one added a second mark.
Decision: every user-facing greeting or message returned by the package ends with exactly one "!", never two or more.
Alternatives: free style per function, dropped because the tests compare exact strings.
Consequences: a new greeting that wants more emphasis uses words, not extra marks.
