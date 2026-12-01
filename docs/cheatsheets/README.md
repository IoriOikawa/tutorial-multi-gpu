# GPU 调试、性能分析与 UCX 速查

[English](README.en.md) | [简体中文](README.md) | [日本語](README.ja.md)

为 SC26 多 GPU 练习查找随手可用的调试与分析笔记。

归档日期：2026-12-01。读者：复习课程或调试 Jacobi/MPI 程序的学习者。

## 打开速查表

- **CUDA 调试与 GPU 性能分析（2 页）：** [中文](SC26_GPU_Debugging_Profiling_Cheatsheet.pdf) · [English](SC26_GPU_Debugging_Profiling_Cheatsheet.en.pdf) · [日本語](SC26_GPU_Debugging_Profiling_Cheatsheet.ja.pdf)。涵盖 Compute Sanitizer、CUDA-GDB、core dump、Nsight Systems、NVTX 和 Nsight Compute。
- **UCX Debugging Cheatsheet（1 页）：** [中文](UCX_Debugging_Cheatsheet_SC26.pdf) · [English](UCX_Debugging_Cheatsheet_SC26.en.pdf) · [日本語](UCX_Debugging_Cheatsheet_SC26.ja.pdf)。涵盖环境检查、日志、传输选择、rendezvous、staging 对照与 Jacobi A/B 实验。

中文原件的字节、署名和内嵌内容凭证保持不变。英文、日文版是单独标明的 AI 辅助译本，保留来源、命令参数与限制说明。两种语言共用命令源码；[可编辑译文与排版脚本](source/README.md)可用于后续维护。

## 来源与使用范围

这些是用户提供、AI 辅助整理的学习笔记，并非讲师发布的官方速查表。GPU 笔记注明参考 Laura Morgenstern 的讲义，相关原资料见[性能分析与调试工具](../../05-L_Performance_and_debugging_tools/slides.pdf)。UCX 笔记注明参考 Simon Garcia de Gonzalo / Lena Oden 的讲义第 25–27 页，见[多 GPU 优化策略](../../03-L_Optimization_techniques_for_multi-GPU_applications/slides.pdf)。

两份中文原件中没有单独的许可声明；译本保留原有来源说明，原讲义及引用内容的权利与许可仍以其原始声明为准。

命令示例依赖工具版本、GPU allocation 和站点环境，本次归档没有执行或重新验证这些命令。GPU 笔记里的早期性能数字是历史现场观测；最新验证结果与限制请看 [2026-11-16 研究日志](../../research/2026-11-16/README.md)和[发现分析](../../research/2026-11-16/FINDINGS.md)。速查笔记不替代实验原始证据。

## 核对文件完整性

在本目录运行：

```sh
shasum -a 256 -c SHA256SUMS
```

[provenance.json](provenance.json)记录原件及译本的页数、字节数、来源关系和 SHA-256；[SHA256SUMS](SHA256SUMS)核对全部 6 份 PDF。[翻译检查记录](translation-checks.json)记录内容、命令、字体、文本提取与逐页显示检查。
