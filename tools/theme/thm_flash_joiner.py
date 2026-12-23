import re
import shutil
import tarfile
import tempfile
import tkinter as tk
from pathlib import Path, PurePosixPath
from tkinter import filedialog, messagebox, ttk

BASE_DIR = Path.cwd()
THM_DIR = str(BASE_DIR)
SWF_DIR = str(BASE_DIR)
OUTPUT_DIR = BASE_DIR / "build" / "theme"

DESKTOP_STYLE_RE = re.compile(
    r'<Desktop_style\s+Type="File"\s+Source="[^"]+"\s*/>',
    re.IGNORECASE,
)
THEME_TAG_RE = re.compile(r'<Sony_Ericsson_theme\b[^>]*>', re.IGNORECASE)


def sanitize_part(part: str) -> str:
    # Leading/trailing spaces can cause trouble on Windows.
    # Keep inner spaces and special characters, trim only the edges.
    return part.strip()


def safe_extract_tar(tar_path: Path, extract_dir: Path) -> None:
    """
    Extract the tar safely and a little more tolerantly.
    Strips spaces at the edges of folder and file names.
    """
    extract_dir.mkdir(parents=True, exist_ok=True)

    with tarfile.open(tar_path, "r") as tar:
        for member in tar.getmembers():
            # Normalize path parts
            parts = [sanitize_part(p) for p in PurePosixPath(member.name).parts if p not in ("", ".", "..")]
            if not parts:
                continue

            safe_rel = Path(*parts)
            target = extract_dir / safe_rel

            if member.isdir():
                target.mkdir(parents=True, exist_ok=True)
                continue

            if member.issym() or member.islnk():
                # No links are expected in theme archives; skip them for safety.
                continue

            target.parent.mkdir(parents=True, exist_ok=True)
            src = tar.extractfile(member)
            if src is None:
                continue
            with src, open(target, "wb") as out:
                shutil.copyfileobj(src, out)


def find_theme_xml(root: Path) -> Path:
    # Look for an exact Theme.xml first.
    for p in root.rglob("Theme.xml"):
        return p
    for p in root.rglob("theme.xml"):
        return p

    # Then any xml.
    xmls = list(root.rglob("*.xml"))
    if xmls:
        # No Theme.xml: use the first xml found.
        return xmls[0]

    raise FileNotFoundError("Theme.xml not found.")


def patch_theme_xml(theme_xml_path: Path, swf_name: str) -> None:
    text = theme_xml_path.read_text(encoding="utf-8", errors="ignore")
    new_line = f'<Desktop_style Type="File" Source="{swf_name}"/>'

    if DESKTOP_STYLE_RE.search(text):
        text = DESKTOP_STYLE_RE.sub(new_line, text, count=1)
    else:
        match = THEME_TAG_RE.search(text)
        if not match:
            raise ValueError("No <Sony_Ericsson_theme ...> tag found in Theme.xml.")
        insert_pos = match.end()
        text = text[:insert_pos] + "\n" + new_line + text[insert_pos:]

    theme_xml_path.write_text(text, encoding="utf-8", newline="\n")


def repack_folder_to_tar(source_dir: Path, tar_path: Path) -> None:
    with tarfile.open(tar_path, "w") as tar:
        for item in sorted(source_dir.iterdir(), key=lambda p: p.name.lower()):
            tar.add(item, arcname=item.name)


def build_thm(input_thm: Path, input_swf: Path) -> Path:
    if not input_thm.exists():
        raise FileNotFoundError("THM file not found.")
    if not input_swf.exists():
        raise FileNotFoundError("SWF file not found.")
    if input_thm.suffix.lower() != ".thm":
        raise ValueError("The selected file must have a .thm extension.")
    if input_swf.suffix.lower() != ".swf":
        raise ValueError("The selected file must have a .swf extension.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUTPUT_DIR / input_thm.name

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        work_dir = tmp_path / "work"
        work_dir.mkdir()

        safe_extract_tar(input_thm, work_dir)

        theme_xml = find_theme_xml(work_dir)
        patch_theme_xml(theme_xml, input_swf.name)

        # NOTE: the SWF is NOT copied into the archive. Only the Desktop_style
        # source in Theme.xml is updated with the name of the selected SWF.
        # (The SWF is selected only to get the file name to write into the XML.)

        tar_path = tmp_path / "out.tar"
        repack_folder_to_tar(work_dir, tar_path)
        shutil.copy2(tar_path, out_path)

    return out_path


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("W810i THM Joiner — Theme.xml only (SWF is not added to the archive)")
        self.geometry("860x240")
        self.resizable(False, False)

        self.thm_var = tk.StringVar()
        self.swf_var = tk.StringVar()
        self.status_var = tk.StringVar(value=f"Output folder: {OUTPUT_DIR}")

        self._build_ui()

    def _build_ui(self):
        frame = ttk.Frame(self, padding=12)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="THM file:").grid(row=0, column=0, sticky="w", pady=8)
        ttk.Entry(frame, textvariable=self.thm_var, width=78).grid(row=0, column=1, sticky="we", pady=8)
        ttk.Button(frame, text="Select THM", command=self.pick_thm).grid(row=0, column=2, padx=6)

        ttk.Label(frame, text="SWF file:").grid(row=1, column=0, sticky="w", pady=8)
        ttk.Entry(frame, textvariable=self.swf_var, width=78).grid(row=1, column=1, sticky="we", pady=8)
        ttk.Button(frame, text="Select SWF", command=self.pick_swf).grid(row=1, column=2, padx=6)

        ttk.Button(frame, text="Join", command=self.run).grid(row=2, column=1, sticky="e", pady=18)
        ttk.Label(frame, textvariable=self.status_var).grid(row=3, column=0, columnspan=3, sticky="w")

        frame.columnconfigure(1, weight=1)

    def pick_thm(self):
        path = filedialog.askopenfilename(
            parent=self,
            title="Select THM",
            initialdir=THM_DIR,
            filetypes=[("THM files", "*.thm"), ("All files", "*.*")],
        )
        if path:
            self.thm_var.set(path)

    def pick_swf(self):
        path = filedialog.askopenfilename(
            parent=self,
            title="Select SWF",
            initialdir=SWF_DIR,
            filetypes=[("SWF files", "*.swf"), ("All files", "*.*")],
        )
        if path:
            self.swf_var.set(path)

    def run(self):
        try:
            self.status_var.set("Working...")
            self.update_idletasks()

            thm_path = Path(self.thm_var.get().strip())
            swf_path = Path(self.swf_var.get().strip())
            result = build_thm(thm_path, swf_path)

            self.status_var.set(f"Done: {result}")
            messagebox.showinfo("Success", f"New theme created:\n{result}")
        except Exception as e:
            self.status_var.set("An error occurred")
            messagebox.showerror("Error", str(e))


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
