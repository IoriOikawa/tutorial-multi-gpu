# GPU 调试、性能分析与 UCX 速查

[English](README.en.md) | [简体中文](README.md) | [日本語](README.ja.md)

为 SC26 多 GPU 练习查找随手可用的调试与分析笔记。

归档日期：2026-12-01。读者：复习课程或调试 Jacobi/MPI 程序的学习者。

## 打开速查表

- [CUDA 调试与 GPU 性能分析速查](SC26_GPU_Debugging_Profiling_Cheatsheet.pdf)：2 页。涵盖 Compute Sanitizer、CUDA-GDB、core dump、Nsight Systems、NVTX 和 Nsight Compute。
- [UCX Debugging Cheatsheet](UCX_Debugging_Cheatsheet_SC26.pdf)：1 页。涵盖环境检查、日志、传输选择、rendezvous、staging 对照与 Jacobi A/B 实验。

两份 PDF 均为中文说明与英文命令。文件按收到时的字节保存，署名和内嵌内容凭证保留；本页提供三语导航，PDF 本身未翻译或修改。

## 来源与使用范围

这些是用户提供、AI 辅助整理的学习笔记，并非讲师发布的官方速查表。GPU 笔记注明参考 Laura Morgenstern 的讲义，相关原资料见[性能分析与调试工具](../../05-L_Performance_and_debugging_tools/slides.pdf)。UCX 笔记注明参考 Simon Garcia de Gonzalo / Lena Oden 的讲义第 25–27 页，见[多 GPU 优化策略](../../03-L_Optimization_techniques_for_multi-GPU_applications/slides.pdf)。

PDF 中没有单独的许可声明；保留原有来源说明，原讲义及引用内容的权利与许可仍以其原始声明为准。

命令示例依赖工具版本、GPU allocation 和站点环境，本次归档没有执行或重新验证这些命令。GPU 笔记里的早期性能数字是历史现场观测；最新验证结果与限制请看 [2026-11-16 研究日志](../../research/2026-11-16/README.md)和[发现分析](../../research/2026-11-16/FINDINGS.md)。速查笔记不替代实验原始证据。

## 核对文件完整性

在本目录运行：

```sh
shasum -a 256 -c SHA256SUMS
```

[provenance.json](provenance.json)记录页数、字节数和 SHA-256；[SHA256SUMS](SHA256SUMS)可核对两份 PDF 是否保持原样。
