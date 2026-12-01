# GPU デバッグ・性能分析と UCX の早見表

[English](README.en.md) | [简体中文](README.md) | [日本語](README.ja.md)

SC26 のマルチ GPU 演習で使うデバッグ・性能分析の学習ノートを探す資料です。

保存日：2026-12-01。読者：講習を復習する人、Jacobi/MPI プログラムを調べる人。

## 早見表を開く

- **CUDA デバッグと GPU 性能分析（2 ページ）：** [中文](SC26_GPU_Debugging_Profiling_Cheatsheet.pdf) · [English](SC26_GPU_Debugging_Profiling_Cheatsheet.en.pdf) · [日本語](SC26_GPU_Debugging_Profiling_Cheatsheet.ja.pdf)。Compute Sanitizer、CUDA-GDB、core dump、Nsight Systems、NVTX、Nsight Compute を扱います。
- **UCX Debugging Cheatsheet（1 ページ）：** [中文](UCX_Debugging_Cheatsheet_SC26.pdf) · [English](UCX_Debugging_Cheatsheet_SC26.en.pdf) · [日本語](UCX_Debugging_Cheatsheet_SC26.ja.pdf)。環境確認、ログ、transport 選択、rendezvous、staging 比較、Jacobi の A/B 実験を扱います。

中国語の原本はバイト列、出典表示、埋め込まれた Content Credentials を保持しています。英語・日本語版は AI 支援の翻訳と明示し、出典、コマンド引数、制約を残しています。両言語でコマンドのソースを共有し、[編集可能な訳文と生成スクリプト](source/README.md)も保存しています。

## 出典と対象範囲

これらはユーザー提供の AI 支援による学習ノートで、講師の公式早見表ではありません。GPU ノートは Laura Morgenstern の講義を出典としています。関連資料は[性能分析・デバッグツール](../../05-L_Performance_and_debugging_tools/slides.pdf)にあります。UCX ノートは Simon Garcia de Gonzalo / Lena Oden のスライド 25–27 ページを出典としています。[マルチ GPU アプリケーションの最適化](../../03-L_Optimization_techniques_for_multi-GPU_applications/slides.pdf)を参照してください。

中国語原本 2 件に独立したライセンス表示はありません。訳本も元の出典表示を保ち、講義資料や引用部分の権利・ライセンスは各資料の元の表示に従います。

コマンド例はツールの版、GPU allocation、サイト設定に依存し、今回の保存作業では実行・再検証していません。GPU ノートの初期性能値は過去の観測です。後の検証結果と制約は[2026-11-16 の研究記録](../../research/2026-11-16/README.ja.md)と[知見・分析](../../research/2026-11-16/FINDINGS.ja.md)にあります。早見表は実験の元の証拠を代替しません。

## ファイルの完全性を確認する

このディレクトリで実行します。

```sh
shasum -a 256 -c SHA256SUMS
```

[provenance.json](provenance.json)に原本・訳本のページ数、バイト数、派生関係、SHA-256 を記録しています。[SHA256SUMS](SHA256SUMS)で PDF 全 6 件を確認できます。[翻訳の確認記録](translation-checks.json)には内容、コマンド、フォント、抽出、全ページの表示確認を記録しています。
