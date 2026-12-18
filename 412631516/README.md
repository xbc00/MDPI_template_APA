# MDPI APA 2027 LaTeX 範本

這個專案提供 MDPI APA 格式的 LaTeX 論文範本，適合用來撰寫及排版投稿稿件。目前的 `.tex` 檔仍是示範內容，投稿前請替換所有範例文字、作者資料及參考文獻，並確認目標期刊的最新投稿規範。

## 專案內容

```text
.
├── Definitions/                 # MDPI 文件類別、引用格式、期刊資料與圖示
├── template_APA_2027.tex        # 論文主檔
├── template_APA_2027.pdf        # 範本 PDF 預覽
└── .gitignore                   # 忽略 LaTeX 編譯產物及暫存檔
```

## 編譯需求

- 安裝 TeX Live 或 MiKTeX，並確保已安裝 MDPI 範本所需的 LaTeX 套件。
- 此文件使用 `Definitions/mdpi.cls` 的 pdfLaTeX 版本；範本含有 EPS 圖檔，請確認 TeX 發行版具備 EPS 轉換支援（例如 `epstopdf`）。

在專案目錄中執行以下命令產生 PDF：

```bash
pdflatex template_APA_2027.tex
pdflatex template_APA_2027.tex
```

第二次編譯可更新目錄、引用及交叉參照。也可以在 LaTeX 編輯器中開啟 `template_APA_2027.tex`，並選擇 pdfLaTeX 編譯器。

## 開始撰寫

1. 編輯 `template_APA_2027.tex`，更新標題、作者、機構、摘要及關鍵字。
2. 以實際研究內容取代範例章節、圖表、附錄和聲明文字。
3. 更新文件末尾的參考文獻；目前範例使用內嵌的 `thebibliography`。
4. 確認 `\documentclass` 中的期刊選項、文章類型及作者數量設定符合投稿需求。
5. 編譯並檢查輸出的 PDF，以及目標期刊的作者指南。

## 注意事項

- `submit`、`moreauthors` 等文件選項會影響稿件格式；範本中附有可選設定的說明，請依實際情況調整。
- `Definitions/` 內的 `.cls`、`.sty`、`.bst` 和圖示檔是範本支援檔，編譯時需要保留。
- 範本提供的文字、姓名、機構、日期及引用均為佔位範例，不應直接作為實際稿件內容。
