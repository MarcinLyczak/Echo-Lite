# DOI workflow (GitHub → Zenodo)

- GitHub release contains the final paper *without* an embedded DOI.
- Zenodo deposit then mints the DOI for the released artifacts.
- The DOI is recorded in the Zenodo record (and optionally in `CITATION.cff` in a subsequent release).

Rationale: embedding a release fingerprint or DOI inside the same frozen bundle creates a self-update loop and changes hashes.
