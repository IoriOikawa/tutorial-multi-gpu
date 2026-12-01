# GPU デバッグ・性能分析と UCX の早見表

[English](README.en.md) | [简体中文](README.md) | [日本語](README.ja.md)

SC26 のマルチ GPU 演習で使うデバッグ・性能分析の学習ノートを探す資料です。

保存日：2026-12-01。読者：講習を復習する人、Jacobi/MPI プログラムを調べる人。

## 早見表を開く

- [CUDA デバッグと GPU 性能分析](SC26_GPU_Debugging_Profiling_Cheatsheet.pdf)：2 ページ。Compute Sanitizer、CUDA-GDB、core dump、Nsight Systems、NVTX、Nsight Compute を扱います。
- [UCX Debugging Cheatsheet](UCX_Debugging_Cheatsheet_SC26.pdf)：1 ページ。環境確認、ログ、transport 選択、rendezvous、staging 比較、Jacobi の A/B 実験を扱います。

両 PDF は中国語の説明と英語のコマンドで構成されています。受領時のバイト列、出典表示、埋め込まれた Content Credentials を保持しています。本索引は三言語ですが、PDF 本体は翻訳・変更していません。

## 出典と対象範囲

これらはユーザー提供の AI 支援による学習ノートで、講師の公式早見表ではありません。GPU ノートは Laura Morgenstern の講義を出典としています。関連資料は[性能分析・デバッグツール](../../05-L_Performance_and_debugging_tools/slides.pdf)にあります。UCX ノートは Simon Garcia de Gonzalo / Lena Oden のスライド 25–27 ページを出典としています。[マルチ GPU アプリケーションの最適化](../../03-L_Optimization_techniques_for_multi-GPU_applications/slides.pdf)を参照してください。

PDF 内に独立したライセンス表示はありません。元の出典表示を保ち、講義資料や引用部分の権利・ライセンスは各資料の元の表示に従います。

コマンド例はツールの版、GPU allocation、サイト設定に依存し、今回の保存作業では実行・再検証していません。GPU ノートの初期性能値は過去の観測です。後の検証結果と制約は[2026-11-16 の研究記録](../../research/2026-11-16/README.ja.md)と[知見・分析](../../research/2026-11-16/FINDINGS.ja.md)にあります。早見表は実験の元の証拠を代替しません。

## ファイルの完全性を確認する

このディレクトリで実行します。

```sh
shasum -a 256 -c SHA256SUMS
```

[provenance.json](provenance.json)にページ数、バイト数、SHA-256 を記録しています。[SHA256SUMS](SHA256SUMS)で PDF 2 件が変更されていないことを確認できます。
