# GPU debugging, profiling and UCX quick references

[English](README.en.md) | [简体中文](README.md) | [日本語](README.ja.md)

Find practical debugging and profiling notes for the SC26 multi-GPU exercises.

Archived: 2026-12-01. Audience: learners reviewing the course or debugging Jacobi/MPI programs.

## Open the cheatsheets

- [CUDA debugging and GPU profiling](SC26_GPU_Debugging_Profiling_Cheatsheet.pdf): 2 pages covering Compute Sanitizer, CUDA-GDB, core dumps, Nsight Systems, NVTX and Nsight Compute.
- [UCX Debugging Cheatsheet](UCX_Debugging_Cheatsheet_SC26.pdf): 1 page covering environment checks, logging, transport selection, rendezvous, staging comparisons and Jacobi A/B experiments.

Both PDFs contain Chinese explanations and English commands. Their original bytes, source credits and embedded Content Credentials are preserved. This index offers three-language navigation; the PDFs have not been translated or edited.

## Sources and scope

These are user-provided, AI-assisted study notes, not official instructor handouts. The GPU notes credit Laura Morgenstern's lecture; related source material is in [Performance and Debugging Tools](../../05-L_Performance_and_debugging_tools/slides.pdf). The UCX notes credit slides 25–27 from Simon Garcia de Gonzalo / Lena Oden; see [Optimizing Strategies for Multi-GPU Applications](../../03-L_Optimization_techniques_for_multi-GPU_applications/slides.pdf).

Neither PDF contains a standalone license statement. Existing source credits are retained; rights and licenses for the lectures and quoted material remain subject to their original notices.

Command examples depend on tool versions, GPU allocations and site configuration. They were not executed or revalidated during archiving. Early performance figures in the GPU notes are historical observations; consult the [2026-11-16 research log](../../research/2026-11-16/README.en.md) and [findings](../../research/2026-11-16/FINDINGS.en.md) for later validation and limitations. Quick references do not replace original experimental evidence.

## Verify file integrity

Run from this directory:

```sh
shasum -a 256 -c SHA256SUMS
```

[provenance.json](provenance.json) records page counts, byte counts and SHA-256 hashes. [SHA256SUMS](SHA256SUMS) verifies the two unchanged PDFs.
