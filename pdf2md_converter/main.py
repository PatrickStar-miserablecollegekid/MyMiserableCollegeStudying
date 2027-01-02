
from pathlib import Path
from markitdown import MarkItDown
import logging
import threading
import queue
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinter.scrolledtext import ScrolledText
import subprocess


# ==================================
# 1. Configuration
# ==================================

BASE_DIR = Path(__file__).resolve().parent

OUTPUT_FOLDER = BASE_DIR / "converted"
LOG_FOLDER = BASE_DIR / "logs"
LOG_FILE = LOG_FOLDER / "conversion.log"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
LOG_FOLDER.mkdir(parents=True, exist_ok=True)


# ==================================
# 2. GUI Application
# ==================================

class PDFConverterApp:

    def __init__(self, root):
        self.root = root
        self.root.title("PDF to Markdown Converter")
        self.root.geometry("760x600")
        self.root.minsize(650, 500)

        self.selected_files = []
        self.input_mode = None
        self.input_folder = None

        self.log_queue = queue.Queue()
        self.is_running = False

        self.create_widgets()
        self.check_queue()

    # ==================================
    # 3. GUI Layout
    # ==================================

    def create_widgets(self):

        title = ttk.Label(
            self.root,
            text="PDF to Markdown Converter",
            font=("Arial", 18, "bold")
        )
        title.pack(pady=15)

        # Input selection
        input_frame = ttk.LabelFrame(
            self.root,
            text="Input Selection",
            padding=12
        )
        input_frame.pack(fill="x", padx=15, pady=5)

        button_frame = ttk.Frame(input_frame)
        button_frame.pack(anchor="w")

        self.folder_button = ttk.Button(
            button_frame,
            text="Select Folder",
            command=self.select_folder
        )
        self.folder_button.pack(side="left", padx=5)

        self.files_button = ttk.Button(
            button_frame,
            text="Select PDF Files",
            command=self.select_files
        )
        self.files_button.pack(side="left", padx=5)

        self.clear_button = ttk.Button(
            button_frame,
            text="Clear Selection",
            command=self.clear_selection
        )
        self.clear_button.pack(side="left", padx=5)

        self.input_label = ttk.Label(
            input_frame,
            text="No input selected.",
            wraplength=680
        )
        self.input_label.pack(anchor="w", pady=10)

        # Output
        output_frame = ttk.LabelFrame(
            self.root,
            text="Output Location",
            padding=12
        )
        output_frame.pack(fill="x", padx=15, pady=5)

        self.output_label = ttk.Label(
            output_frame,
            text=str(OUTPUT_FOLDER),
            wraplength=680
        )
        self.output_label.pack(anchor="w")

        # Controls
        control_frame = ttk.Frame(self.root)
        control_frame.pack(fill="x", padx=15, pady=12)

        self.start_button = ttk.Button(
            control_frame,
            text="Start Conversion",
            command=self.start_conversion
        )
        self.start_button.pack(side="left", padx=5)

        self.open_button = ttk.Button(
            control_frame,
            text="Open Output Folder",
            command=self.open_output_folder
        )
        self.open_button.pack(side="left", padx=5)

        # Progress
        self.progress = ttk.Progressbar(
            self.root,
            mode="determinate"
        )
        self.progress.pack(fill="x", padx=20, pady=5)

        self.status_label = ttk.Label(
            self.root,
            text="Ready"
        )
        self.status_label.pack(anchor="w", padx=20)

        # Log display
        log_frame = ttk.LabelFrame(
            self.root,
            text="Conversion Log",
            padding=10
        )
        log_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        self.log_text = ScrolledText(
            log_frame,
            height=15,
            state="disabled"
        )
        self.log_text.pack(fill="both", expand=True)

    # ==================================
    # 4. Input Selection
    # ==================================

    def select_folder(self):

        folder = filedialog.askdirectory(
            title="Select PDF Folder"
        )

        if not folder:
            return

        self.input_folder = Path(folder)

        self.selected_files = sorted(
            file for file in self.input_folder.rglob("*")
            if file.is_file() and file.suffix.lower() == ".pdf"
        )

        self.input_mode = "folder"

        self.input_label.config(
            text=f"Folder: {self.input_folder}\n"
                 f"PDF files found: {len(self.selected_files)}"
        )

        self.write_log(
            f"Selected folder: {self.input_folder}"
        )
        self.write_log(
            f"PDF files found: {len(self.selected_files)}"
        )

    def select_files(self):

        files = filedialog.askopenfilenames(
            title="Select PDF Files",
            filetypes=[
                ("PDF files", "*.pdf"),
                ("All files", "*.*")
            ]
        )

        if not files:
            return

        self.selected_files = [
            Path(file) for file in files
        ]

        self.input_mode = "files"
        self.input_folder = None

        self.input_label.config(
            text=f"Selected PDF files: {len(self.selected_files)}"
        )

        self.write_log(
            f"Selected {len(self.selected_files)} PDF files."
        )

    def clear_selection(self):

        self.selected_files = []
        self.input_mode = None
        self.input_folder = None

        self.input_label.config(
            text="No input selected."
        )

        self.write_log("Input selection cleared.")

    # ==================================
    # 5. Logging
    # ==================================

    def write_log(self, message):

        self.log_text.config(state="normal")
        self.log_text.insert("end", message + "\n")
        self.log_text.see("end")
        self.log_text.config(state="disabled")

    # ==================================
    # 6. Start Conversion
    # ==================================

    def start_conversion(self):

        if self.is_running:
            return

        if not self.selected_files:
            messagebox.showwarning(
                "No PDF Files",
                "Please select a folder or PDF files first."
            )
            return

        self.is_running = True

        self.start_button.config(state="disabled")
        self.folder_button.config(state="disabled")
        self.files_button.config(state="disabled")
        self.clear_button.config(state="disabled")

        self.progress["value"] = 0
        self.progress["maximum"] = len(self.selected_files)

        worker = threading.Thread(
            target=self.convert_files,
            args=(
                list(self.selected_files),
                self.input_mode,
                self.input_folder
            ),
            daemon=True
        )
        worker.start()

    # ==================================
    # 7. Convert PDF Files
    # ==================================

    def convert_files(self, pdf_files, mode, input_folder):

        total = len(pdf_files)
        success = 0
        failed = 0
        skipped = 0

        logger = logging.getLogger("PDFConverter")
        logger.setLevel(logging.INFO)
        logger.propagate = False

        try:

            file_handler = logging.FileHandler(
                LOG_FILE,
                encoding="utf-8"
            )

            file_handler.setFormatter(
                logging.Formatter(
                    "%(asctime)s | %(levelname)s | %(message)s"
                )
            )

            logger.addHandler(file_handler)

            md = MarkItDown()

            logger.info("=" * 45)
            logger.info("PDF to Markdown Converter started")
            logger.info(f"PDF files found: {total}")

            for index, pdf_file in enumerate(pdf_files, start=1):

                # Determine output path
                if mode == "folder":

                    relative_path = pdf_file.relative_to(
                        input_folder
                    )

                    output_file = (
                        OUTPUT_FOLDER / relative_path
                    ).with_suffix(".md")

                    display_name = str(relative_path)

                else:

                    output_file = (
                        OUTPUT_FOLDER / f"{pdf_file.stem}.md"
                    )

                    display_name = pdf_file.name

                output_file.parent.mkdir(
                    parents=True,
                    exist_ok=True
                )

                # Skip existing files
                if output_file.exists():

                    logger.warning(
                        f"SKIPPED: {display_name}"
                    )

                    skipped += 1

                else:

                    try:

                        logger.info(
                            f"CONVERTING: {display_name}"
                        )

                        result = md.convert(str(pdf_file))

                        output_file.write_text(
                            result.text_content,
                            encoding="utf-8"
                        )

                        logger.info(
                            f"SUCCESS: {output_file}"
                        )

                        success += 1

                    except Exception:

                        logger.exception(
                            f"FAILED: {display_name}"
                        )

                        failed += 1

                self.log_queue.put(
                    ("log", logger.handlers[0].formatter.format(
                        logging.LogRecord(
                            name="PDFConverter",
                            level=logging.INFO,
                            pathname="",
                            lineno=0,
                            msg=f"Processed {index}/{total}",
                            args=(),
                            exc_info=None
                        )
                    ))
                )

                self.log_queue.put(
                    ("progress", index, total)
                )

            logger.info("=" * 45)
            logger.info("CONVERSION SUMMARY")
            logger.info(f"Total PDF files: {total}")
            logger.info(f"Successful: {success}")
            logger.info(f"Failed: {failed}")
            logger.info(f"Skipped: {skipped}")
            logger.info("Conversion process completed.")
            logger.info("=" * 45)

            self.log_queue.put(
                ("done", total, success, failed, skipped)
            )

        except Exception as error:

            logger.exception("Conversion process error.")

            self.log_queue.put(
                ("error", str(error))
            )

        finally:

            for handler in logger.handlers[:]:
                handler.close()
                logger.removeHandler(handler)

    # ==================================
    # 8. Update GUI
    # ==================================

    def check_queue(self):

        try:

            while True:

                message = self.log_queue.get_nowait()
                event = message[0]

                if event == "log":

                    self.write_log(message[1])

                elif event == "progress":

                    index, total = message[1:]

                    self.progress["value"] = index

                    self.status_label.config(
                        text=f"Processing: {index}/{total}"
                    )

                elif event == "done":

                    total, success, failed, skipped = message[1:]

                    self.write_log("")
                    self.write_log("CONVERSION SUMMARY")
                    self.write_log(f"Total: {total}")
                    self.write_log(f"Successful: {success}")
                    self.write_log(f"Failed: {failed}")
                    self.write_log(f"Skipped: {skipped}")

                    self.status_label.config(
                        text="Conversion completed."
                    )

                    messagebox.showinfo(
                        "Conversion Completed",
                        f"Total: {total}\n"
                        f"Successful: {success}\n"
                        f"Failed: {failed}\n"
                        f"Skipped: {skipped}"
                    )

                    self.finish_conversion()

                elif event == "error":

                    messagebox.showerror(
                        "Conversion Error",
                        message[1]
                    )

                    self.status_label.config(
                        text="Conversion failed."
                    )

                    self.finish_conversion()

        except queue.Empty:
            pass

        self.root.after(100, self.check_queue)

    def finish_conversion(self):

        self.is_running = False

        self.start_button.config(state="normal")
        self.folder_button.config(state="normal")
        self.files_button.config(state="normal")
        self.clear_button.config(state="normal")

    # ==================================
    # 9. Open Output Folder
    # ==================================

    def open_output_folder(self):

        OUTPUT_FOLDER.mkdir(
            parents=True,
            exist_ok=True
        )

        subprocess.run([
            "open",
            str(OUTPUT_FOLDER)
        ])


# ==================================
# 10. Run Application
# ==================================

if __name__ == "__main__":

    root = tk.Tk()
    app = PDFConverterApp(root)
    root.mainloop()
