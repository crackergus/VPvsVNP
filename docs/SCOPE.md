# Mathematical scope and limitations

The accepted objects are the five published Lean targets. Acceptance establishes the formal checking outcomes recorded in the logs under the permitted axioms, checker implementations, operating systems and hardware used for this run.

Mathlib's compiled cache was used rather than rebuilding all of Mathlib. Source hashes and cache provenance are recorded, but no new machine-checked correspondence between every cached object and its source file is claimed. Comparator and the replay kernels check the exported formal environments. The semantic interpretation of their definitions remains a separate review task.

## Preliminary semantic inspection

The inspection covered `Statement.lean`, `Solution.lean`, `Challenge.lean`, the terminal statements in `Paper/Fields.lean` and `Paper/Approximate.lean`, and passages relevant to [upstream issue 57](https://github.com/anthropics/formal-math/issues/57).

The statement defines arithmetic circuits by ordered polynomial values, using arbitrary constants, variables and binary addition/multiplication with references to earlier gates. The output must occur within the gate budget. This permits sharing and does not impose a formula, monotonicity or depth restriction. It concerns formal polynomials.

The Hamiltonian-cycle lower bound quantifies over all fields. The permanent bound excludes characteristic two. The positive constant is absolute, while the eventual size threshold may depend on characteristic. The wrapper handles impossible field characteristics using the prime-or-zero theorem. Approximation is defined coefficientwise using Laurent series: negative coefficients in the series parameter vanish and the constant coefficient is the target polynomial.

No independent Lean bridge to textbook class definitions was produced. In particular, equivalence of the Laurent-series formulation with every geometric closure convention over arbitrary base fields was not established here. The paper's Appendix Q documents differences between prose and formalization. Remark N.6 on determinantal complexity is outside the formalized numbered results.

For K.3, `lem_circuit_phi` supplies degree and canonical-code evaluations; it does not identify the clause polynomial with the globally displayed word-sum polynomial. For I.1, equality of total accepting weight does not entail a bijection of all accepting runs when zero-weight branches occur. These are semantic/expository review points, not counterexamples to the checked terminal theorems in this report.

## OpenAI comparison

The comparison used [OpenAI math](https://github.com/openai/math) at `3344da59991ed94f9ba711217b29c1d760badfa6`, reading the November 23 preprint, its README and selected Lean class/challenge files. The accessed-file hashes are in `evidence/openai-inventory.json`.

That preprint states an `exp(Omega((log n)^(5/4)))` border bound for an explicit VNP family, with consequences for HC and the permanent outside characteristic two. Anthropic states `m^(c*(log_2 m)^(1/3))`, equivalently `exp(Omega((log m)^(4/3)))`. Comparisons require tracking reductions and parameters. The OpenAI catalogue also points to later November 24 manuscripts; those were not audited in this run.

The selected OpenAI exact challenge uses free variables/scalars, binary `+`, `-`, `*` gates and eventual polynomial bounds. Its Nanoda flag was false in the inspected configuration. No OpenAI build, kernel replay or formal equivalence bridge was run here. Agreement between the claims is not treated as mutual validation. No conclusion about Boolean P versus NP is drawn.
