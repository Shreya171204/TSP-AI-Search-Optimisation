"""Execute every notebook in a temporary copy without overwriting results."""
import shutil
import tempfile
from pathlib import Path

import nbformat
from nbclient import NotebookClient


def main():
    """Run notebooks in order with independent kernels and the original data."""
    root = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as temporary:
        copy = Path(temporary) / 'project'
        shutil.copytree(root, copy, ignore=shutil.ignore_patterns('.git'))
        for path in sorted((copy / 'notebooks').glob('*.ipynb')):
            notebook = nbformat.read(path, as_version=4)
            NotebookClient(
                notebook, timeout=3600, kernel_name='python3',
                resources={'metadata': {'path': str(path.parent)}},
            ).execute()
            print(f'PASS: {path.name}', flush=True)


if __name__ == '__main__':
    main()
