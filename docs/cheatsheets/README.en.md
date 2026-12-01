# GPU debugging, profiling and UCX quick references

[English](README.en.md) | [简体中文](README.md) | [日本語](README.ja.md)

Find practical debugging and profiling notes for the SC26 multi-GPU exercises.

Archived: 2026-12-01. Audience: learners reviewing the course or debugging Jacobi/MPI programs.

## Open the cheatsheets

- **CUDA debugging and GPU profiling (2 pages):** [中文](SC26_GPU_Debugging_Profiling_Cheatsheet.pdf) · [English](SC26_GPU_Debugging_Profiling_Cheatsheet.en.pdf) · [日本語](SC26_GPU_Debugging_Profiling_Cheatsheet.ja.pdf). Covers Compute Sanitizer, CUDA-GDB, core dumps, Nsight Systems, NVTX and Nsight Compute.
- **UCX Debugging Cheatsheet (1 page):** [中文](UCX_Debugging_Cheatsheet_SC26.pdf) · [English](UCX_Debugging_Cheatsheet_SC26.en.pdf) · [日本語](UCX_Debugging_Cheatsheet_SC26.ja.pdf). Covers environment checks, logging, transport selection, rendezvous, staging comparisons and Jacobi A/B experiments.

The Chinese originals retain their exact bytes, credits and embedded Content Credentials. English and Japanese editions are separately identified AI-assisted translations preserving sources, command arguments and limitations. Both languages share command source; [editable translations and the renderer](source/README.md) support future maintenance.

## Sources and scope

These are user-provided, AI-assisted study notes, not official instructor handouts. The GPU notes credit Laura Morgenstern's lecture; related source material is in [Performance and Debugging Tools](../../05-L_Performance_and_debugging_tools/slides.pdf). The UCX notes credit slides 25–27 from Simon Garcia de Gonzalo / Lena Oden; see [Optimizing Strategies for Multi-GPU Applications](../../03-L_Optimization_techniques_for_multi-GPU_applications/slides.pdf).

Neither Chinese original contains a standalone license statement. Translations retain source credits; rights and licenses for the lectures and quoted material remain subject to their original notices.

Command examples depend on tool versions, GPU allocations and site configuration. They were not executed or revalidated during archiving. Early performance figures in the GPU notes are historical observations; consult the [2026-11-16 research log](../../research/2026-11-16/README.en.md) and [findings](../../research/2026-11-16/FINDINGS.en.md) for later validation and limitations. Quick references do not replace original experimental evidence.

## Verify file integrity

Run from this directory:

```sh
shasum -a 256 -c SHA256SUMS
```

[provenance.json](provenance.json) records original/translation page counts, byte counts, derivation and SHA-256 hashes. [SHA256SUMS](SHA256SUMS) verifies all 6 PDFs. The [translation check record](translation-checks.json) records content, commands, fonts, extraction and visual checks of every page.
