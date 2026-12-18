# CC152 · How much selective tracing could erase the contrast?

**18 December 2026 · Conditional analysis of published site counts**

[CC152](https://conjectures.claude.com/genome-gazing/152) reports 41 maternal calls and at most four paternal calls among 78 hotspot duplication sites. Outside, 107 of 740 were maternal and 244 paternal. We use four paternal calls for the conservative comparison. The source does not give individual records here.

## Two measures of selection

Let i and j be the total maternal sites inside and outside, including unassigned sites. Let r be the fraction traced among maternal sites divided by the fraction traced among paternal sites, separately in each region.

\[
r_{in}=\frac{41/i}{4/(78-i)},\qquad
r_{out}=\frac{107/j}{244/(740-j)}.
\]

If all sites have a binary parental origin, their labels are correct, and the true maternal share inside is no greater than outside, then i/78 ≤ j/740. The ratio r_in/r_out must be at least the observed traced odds ratio, 41×244/(4×107) = **23.37**. Enumerating integer site counts gives a sharp minimum of **23.3771**. This is a bound on realized tracing fractions in hypothetical complete tables. It gives no probability that the selection process behaved this way.

A second measure asks how small the largest fold difference between maternal and paternal tracing fractions could be in either region. Minimize max(r_in, 1/r_in, r_out, 1/r_out) over the same tables. The minimum is **5.125-fold**. One compatible table has 52 maternal sites inside and 494 outside. The ratios are 5.125 and about 0.2184, and the full maternal share is slightly lower inside. These two minima are optimized separately and may occur in different tables.

If fewer than four paternal calls were present, the minimum fold difference can increase. A zero paternal count requires separate treatment because a finite ratio cannot be calculated when paternal sites exist but none were traced. Random sampling can also produce zero observed calls without a zero underlying tracing probability. The present calculation does not estimate such a probability.

## Label sensitivity and children

Reclassifying maternal calls as paternal changes the bounds. [The table](tracing.csv) covers zero, one, two and five such reclassifications with one to four reported paternal calls. With four reported paternal calls, the minimum largest fold difference is about 3.86 after two reclassifications. These are scenarios, and no error rate has been measured.

The source says at least 74 children contributed 78 hotspot sites. Assuming each site belongs to one child and 74–78 distinct children contributed, 41 maternal sites imply at least 37 children with a maternal site. A strict majority of children is not guaranteed. The minimum is 37/74 = 50% when 74 children contributed. Repeated sites across children or different site definitions could invalidate this bound.

## Reproduce

Run `python3 tracing.py` to regenerate [the scenarios](tracing.csv). The first pair of optimizing counts in each row applies to the minimum largest fold difference. The minimum interaction in the next column is independently optimized. [Tests](test_tracing.py) check the integer bounds with an independent enumeration. Site dependence and source ascertainment remain unresolved. [External studies](ORIGIN_EXTERNAL.md) use broader indel classes and do not replicate the regional contrast.
