# PDF to Markdown Converter

**A Python desktop application for converting PDF documents into Markdown files using Microsoft's MarkItDown.**

**一個使用 Microsoft MarkItDown 開發的 Python 桌面應用程式，可將 PDF 文件轉換成 Markdown 格式。**

---

## 1. Overview | 專案簡介

**English**

PDF to Markdown Converter is a lightweight desktop application built with Python and Tkinter. It provides a graphical interface for converting PDF documents into Markdown files without requiring users to interact with the command line during normal operation.

Users can select either an entire folder or individual PDF files. The application automatically processes the selected documents and saves the converted Markdown files in the output directory.

**繁體中文**

PDF to Markdown Converter 是一個使用 Python 和 Tkinter 開發的輕量級桌面應用程式，提供圖形化操作介面，讓使用者無需透過命令列即可完成 PDF 文件轉換。

使用者可以選擇整個資料夾，或直接選取個別 PDF 檔案。程式會自動處理所選文件，並將轉換後的 Markdown 檔案儲存至指定輸出資料夾。

---

## 2. Features | 主要功能

| Feature | 功能 |
|---|---|
| Folder Selection | Select a folder and automatically find PDF files, including subfolders. 選取資料夾，自動搜尋包括子資料夾在內的 PDF 文件。 |
| Individual File Selection | Select one or multiple PDF files directly. 直接選取一個或多個 PDF 檔案。 |
| PDF to Markdown | Convert PDF documents into Markdown using MarkItDown. 使用 MarkItDown 將 PDF 轉換成 Markdown。 |
| Duplicate Skipping | Skip conversion if the corresponding Markdown file already exists. 若對應的 Markdown 檔案已存在，便自動跳過。 |
| Progress Tracking | Display conversion progress through a progress bar. 透過進度條顯示轉換進度。 |
| Conversion Logging | Record conversion activities and errors in a log file. 將轉換過程及錯誤紀錄至日誌檔案。 |
| Conversion Summary | Display the number of successful, failed, and skipped files. 顯示成功、失敗及跳過的檔案數量。 |
| Output Folder Access | Open the output directory directly from the application. 直接從應用程式開啟輸出資料夾。 |

---

## 3. Requirements | 系統需求

- Python 3
- Microsoft MarkItDown
- Tkinter (usually included with Python installations)

**Note:** Tkinter is used for the graphical user interface and does not require a separate pip installation in standard Python distributions.

**注意：** Tkinter 用於建立圖形化介面，一般 Python 安裝版本已內置，不需要另外透過 pip 安裝。

---

## 4. Installation | 安裝方法

### Step 1: Clone the repository | 複製專案

```bash
git clone https://github.com/PatrickStar-miserablecollegekid/MyMiserableCollegeStudying.git
```

### Step 2: Navigate to the project directory | 進入專案資料夾

```bash
cd "MyMiserableCollegeStudying/PDF-to-Markdown"
```

### Step 3: Create a virtual environment | 建立虛擬環境

```bash
python3 -m venv .venv
```

### Step 4: Activate the virtual environment | 啟動虛擬環境

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### Step 5: Install dependencies | 安裝依賴套件

```bash
python -m pip install "markitdown[pdf]"
```

---

## 5. Usage | 使用方法

### Step 1: Launch the application | 啟動程式

```bash
python main.py
```

### Step 2: Select input files | 選擇輸入文件

The application provides two input methods:

程式提供兩種輸入方式：

**Option A — Select Folder | 選取資料夾**

- Select a folder containing PDF documents.
- The application automatically searches for PDF files in all subfolders.

- 選取包含 PDF 文件的資料夾。
- 程式會自動搜尋該資料夾及其所有子資料夾中的 PDF。

**Option B — Select PDF Files | 選取 PDF 檔案**

- Select one or multiple PDF files directly.
- The selected files do not need to be placed in the `documents` folder.

- 直接選取一個或多個 PDF 檔案。
- 所選檔案不需要預先放入 `documents` 資料夾。

### Step 3: Start conversion | 開始轉換

Click **Start Conversion** to begin processing the selected PDF files.

點擊 **Start Conversion**，程式便會開始處理所選 PDF 文件。

### Step 4: Check the results | 查看結果

The application displays:

- Conversion progress.
- Real-time processing logs.
- Final conversion statistics.

程式會顯示：

- 文件轉換進度。
- 即時處理日誌。
- 最終轉換統計結果。

---

## 6. Output Structure | 輸出結構

The project uses the following directory structure:

專案使用以下資料夾結構：

```text
PDF-to-Markdown/
│
├── main.py
├── README.md
├── .gitignore
│
├── documents/
│   └── example.pdf
│
├── converted/
│   └── example.md
│
└── logs/
    └── conversion.log
```

- `main.py` — Main application source code. 主程式。
- `documents/` — Default input directory for PDF documents. 預設 PDF 輸入資料夾。
- `converted/` — Output directory for converted Markdown files. Markdown 輸出資料夾。
- `logs/` — Directory containing conversion logs. 日誌資料夾。
- `conversion.log` — Records conversion activities and errors. 記錄轉換過程及錯誤。

---

## 7. Duplicate Handling | 重複檔案處理

**English**

To prevent accidental overwriting, the application checks whether the target Markdown file already exists before conversion.

If the output file exists, the application skips that PDF and records it as `SKIPPED` in the log.

**繁體中文**

為避免意外覆蓋原有文件，程式在轉換前會檢查目標 Markdown 檔案是否已存在。

如果輸出檔案已存在，程式便會跳過該 PDF，並在日誌中記錄為 `SKIPPED`。

**Important | 注意**

When selecting individual PDF files, all converted files are saved directly in the `converted` directory using their original filenames.

If two selected PDF files from different locations have the same filename, they will share the same output filename. The subsequent file will be skipped if that Markdown file already exists.

直接選取 PDF 檔案時，所有轉換結果都會以原始檔名儲存在 `converted` 資料夾內。

如果來自不同位置的 PDF 檔案具有相同檔名，便會產生輸出名稱衝突；後續檔案將因目標 Markdown 已存在而被跳過。

---

## 8. Technologies Used | 使用技術

| Technology | Purpose | 用途 |
|---|---|---|
| Python | Core programming language | 核心程式語言 |
| Tkinter | Graphical user interface | 圖形化使用者介面 |
| MarkItDown | PDF-to-Markdown conversion | PDF 轉 Markdown |
| pathlib | File and directory management | 檔案及資料夾管理 |
| logging | Conversion logging and error tracking | 日誌及錯誤紀錄 |
| threading | Background conversion processing | 背景執行轉換工作 |
| queue | Communication between worker thread and GUI | 背景執行緒與介面之間的訊息傳遞 |

---

## 9. Limitations | 已知限制

- Existing Markdown files are skipped rather than overwritten. 已存在的 Markdown 檔案會被跳過，不會自動覆蓋。
- Individual file selection may result in filename conflicts when different PDFs share the same filename. 直接選取檔案時，不同位置的同名 PDF 可能產生名稱衝突。
- Conversion quality depends on the structure and readability of the original PDF. 轉換品質取決於原始 PDF 的結構及可讀性。
- Scanned PDFs may require OCR processing for text extraction. 掃描型 PDF 可能需要 OCR 才能提取文字。

---

## 10. License | 授權

This project is an educational and personal development project.

本專案為個人學習及開發用途而建立。