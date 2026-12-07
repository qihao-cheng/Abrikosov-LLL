# Gaussian certificate probes

These Lean files use the `openai/math` revision `4eaee87548250b2682affda7d05d947c05554bae`, Lean 4.34.1, and Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. The archived November check built the 276 sources in the triangular-certificate subtree and queried 124 selected declarations. The [declaration report](axiom-results.json) lists their names, source lines in the pinned checkout, and actual axiom sets. All 124 report only `propext`, `Classical.choice`, and `Quot.sound`. A separate [report](definition-axioms.json) covers 20 normalization definitions. The full upstream repository build had no recorded successful exit at the close of the audit.

- [AtomicMargins](AtomicMargins.lean) retains positive rational lower margins for both slacks. [MarginArithmetic](MarginArithmetic.lean) checks the scalar constants.
- [AtomicSchur](AtomicSchur.lean) treats the two-sided linear system. [AtomicRetainedBounds](AtomicRetainedBounds.lean) and [AtomicTestTargets](AtomicTestTargets.lean) give bounds and forcing data.
- [AtomicProfileJets](AtomicProfileJets.lean) connects the Schwartz pair to the physical radial profiles. Its imports use the Schur and target modules above.
- [AuditAxioms](AuditAxioms.lean) and [AuditDefinitions](AuditDefinitions.lean) print the corresponding declaration dependencies.

To run the probes, prepare a disposable checkout of the [pinned upstream release](https://github.com/openai/math/tree/4eaee87548250b2682affda7d05d947c05554bae/lean) with its requested toolchain, dependency patches and cached or built Mathlib. From that checkout's `lean` directory, build the imported modules and run the local probe sources as follows. Set both paths to absolute directories before invoking the commands. The example uses a POSIX shell.

```sh
export PROBES=/absolute/path/to/supplement/gl_lattice_notes/lean
export REPLAY_OUT=/absolute/path/to/empty/build-directory
mkdir -p "$REPLAY_OUT"
for module in $(sed -n 's/^import \(OAI[^ ]*\)$/\1/p' "$PROBES"/*.lean | sort -u); do
  lake build "$module" || exit 1
done
lake env sh -ec '
  export LEAN_PATH="$REPLAY_OUT:$LEAN_PATH"
  cd "$PROBES"
  for module in AtomicSchur AtomicRetainedBounds AtomicTestTargets AtomicMargins AtomicProfileJets MarginArithmetic AuditAxioms AuditDefinitions; do
    lean -o "$REPLAY_OUT/$module.olean" "$module.lean"
  done'
```

These checks concern the named Lean statements. The equality classification, disk localization and optical-wall conclusions in the article have separate arguments. The adapted upstream proofs retain their source notices and the [Apache 2.0 license](LICENSE).
