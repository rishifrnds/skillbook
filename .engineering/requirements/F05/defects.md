# REQ-F05 defects

| ID | Found by | Symptom | Root cause | Fix | Regression test | Status |
|---|---|---|---|---|---|---|
| D-01 | test_F_SECRETPATH_alt1/alt2 | F-SECRETPATH reported at line 1 instead of 2 | Pattern consumed the preceding character (`(?:^|[^a-z0-9_])`); in the normalised pass that char is the line separator attributed to the previous line | Lookbehind `(?<![a-z0-9_])` | same tests | fixed |
| D-02 | test_F_BLOB_raw_wrapped_and_boundary | 199-char run flagged; line 1 instead of 2 | Wrapped-blob join started a run with any base64-alphabet line, so the prose word "intro" was joined | A run starts only with a line of 40+ chars | same test | fixed |
| T-01 | test_reversed_scandir_order | RecursionError | Test bug: patched `os.listdir` called itself | Capture real `listdir` before patching | same test | fixed (test defect, not product) |
