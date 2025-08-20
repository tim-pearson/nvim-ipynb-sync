#!/usr/bin/env python3
import nbformat
from pathlib import Path


def ipynb_to_py(ipynb_path, py_path):
    nb = nbformat.read(ipynb_path, as_version=4)
    lines = []
    for cell in nb.cells:
        if cell.cell_type == "code":
            lines.append("# %%")
            lines.extend(cell.source.splitlines())
            lines.append("")
        elif cell.cell_type == "markdown":
            lines.append("# %% [markdown]")
            lines.append('r"""')
            lines.extend(cell.source.splitlines())
            lines.append('"""')
            lines.append("")
    Path(py_path).write_text("\n".join(lines), encoding="utf-8")


def py_to_ipynb(py_path, ipynb_path):
    text = Path(py_path).read_text(encoding="utf-8").splitlines()
    cells = []
    i = 0
    while i < len(text):
        line = text[i]
        if line.startswith("# %% [markdown]"):
            i += 1
            assert text[i].strip().startswith('r"""')
            i += 1
            md_lines = []
            while not text[i].strip().startswith('"""'):
                md_lines.append(text[i])
                i += 1
            i += 1
            cells.append(nbformat.v4.new_markdown_cell("\n".join(md_lines)))
        elif line.startswith("# %%"):
            i += 1
            code_lines = []
            while i < len(text) and not text[i].startswith("# %%"):
                code_lines.append(text[i])
                i += 1
            cells.append(nbformat.v4.new_code_cell("\n".join(code_lines)))
            continue
        else:
            i += 1
    nb = nbformat.v4.new_notebook(cells=cells)
    nbformat.write(nb, ipynb_path)


if __name__ == "__main__":
    import sys

    cmd, src, dest = sys.argv[1:]
    if cmd == "to-py":
        ipynb_to_py(src, dest)
    elif cmd == "to-ipynb":
        py_to_ipynb(src, dest)
