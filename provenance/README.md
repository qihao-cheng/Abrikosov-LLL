# Manuscript history

The [November 4 working draft](2026-11-04/paper/abrikosov_gaussian_certificate.pdf) records a derivation of the sharp magnetic-periodic Abrikosov bound from an assumed planar Gaussian certificate. It treats every positive integer flux, every compatible choice of magnetic boundary phases and every nonzero lowest-Landau-level state. The proof represents the difference from the triangular value as the sum of two nonnegative overlap integrals. A one-flux triangular state attains the bound on a compatible supercell. The sources are preserved with their original draft title, authorship placeholder and statement of assumptions.

## Chronology

| UTC | Record |
| --- | --- |
| November 4, 2026, 14:29:27 | Git records this author and committer time for [commit `29f24fdce994ed1bf5558b639113504e1fb05a12`](https://github.com/qihao-cheng/Abrikosov-LLL/commit/29f24fdce994ed1bf5558b639113504e1fb05a12). The draft contains the [torus theorem](https://github.com/qihao-cheng/Abrikosov-LLL/blob/29f24fdce994ed1bf5558b639113504e1fb05a12/paper/abrikosov_gaussian_certificate.tex#L138-L149) and the [lower-bound proof and attainment argument](https://github.com/qihao-cheng/Abrikosov-LLL/blob/29f24fdce994ed1bf5558b639113504e1fb05a12/paper/abrikosov_gaussian_certificate.tex#L518-L552). A [second formulation in the same commit](https://github.com/qihao-cheng/Abrikosov-LLL/blob/29f24fdce994ed1bf5558b639113504e1fb05a12/paper/merged/torus.tex#L232-L267) states the deficit identity in the theorem itself. |
| November 4, 2026, 14:30:56 | GitHub recorded creation of `refs/heads/main` at that exact commit. The [activity record](2026-11-04/github-activity.json) contains the server timestamp, branch, previous and new object IDs, activity type and record ID. |
| November 12, 2026, 21:56:08 | Giovanni Di Fratta and Valeriy V. Slastikov submitted [arXiv:2611.17543v1](https://arxiv.org/abs/2611.17543v1). Their preprint derives the magnetic-periodic lower bound from a Gaussian minorant and identifies the coefficient in a rotating-condensate limit. |

The GitHub branch record dates the presence of the earlier proof in this repository. The author cites it to document the independent derivation. These records provide no date of public circulation for the working draft. Repository access follows its visibility settings.

## Verification

The [manifest](2026-11-04/manifest.json) lists original repository paths, Git blob IDs, SHA-256 digests and byte lengths. The [main TeX source](2026-11-04/paper/abrikosov_gaussian_certificate.tex) is self-contained. The separate [torus section](2026-11-04/paper/merged/torus.tex) includes its [projection lemma](2026-11-04/paper/merged/projector.tex). The four files were extracted directly from the original Git blobs.

From the repository root, these commands return the same blob ID for the historical source and its preserved copy.

```sh
git rev-parse 29f24fdce994ed1bf5558b639113504e1fb05a12:paper/abrikosov_gaussian_certificate.tex
git hash-object --no-filters provenance/2026-11-04/paper/abrikosov_gaussian_certificate.tex
```

The following read-only GitHub CLI command retrieves the fields saved in the activity record. Access to the repository is required.

```sh
gh api --method GET repos/qihao-cheng/Abrikosov-LLL/activity -f ref=refs/heads/main -f after=2026-11-04T14:29:00Z -f before=2026-11-04T14:32:00Z --jq '.[] | select(.id == 48978105064) | {id,activity_type,timestamp,ref,before,after}'
```
