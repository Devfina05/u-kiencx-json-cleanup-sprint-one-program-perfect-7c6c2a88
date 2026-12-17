# Strategy

Correctness first: Map.has keeps the first record per id untouched (all fields preserved by reference), later duplicates dropped. Comparator uses </> rather than subtraction or string sort, so negatives and large safe integers order numerically. One indexing pass plus the sort: nothing quadratic, no logging, stdlib only.
