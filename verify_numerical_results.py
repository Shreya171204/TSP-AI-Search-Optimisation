"""Reproduce TSP experiments in a temporary copy and compare saved results."""
import shutil
import tempfile
from pathlib import Path
import pandas as pd
import numpy as np
import nbformat
from nbclient import NotebookClient

# Saved CSVs use six decimal places; allow rounding and floating-point noise.
ATOL = 1e-6
SPECS = {
    'parameter_tuning.csv': (['algorithm', 'setting', 'cities', 'seed'], 200),
    'experimental_runs.csv': (['algorithm', 'cities', 'seed'], 300),
    'best_routes.csv': (['algorithm', 'cities'], 10),
    'comparison_summary.csv': (['algorithm', 'cities'], 10),
    'selected_settings.csv': (['algorithm'], 2),
    'statistical_tests.csv': (['cities'], 5),
    'parameter_tuning_summary.csv': (['algorithm', 'setting', 'cities'], 20),
}


def compare(name, old, new, keys, count):
    """Compare all deterministic columns, aligning rows by experiment keys."""
    a, b = (x.sort_values(keys).reset_index(drop=True) for x in (old, new))
    if len(a) != count or len(b) != count or a.duplicated(keys).any() or b.duplicated(keys).any():
        return f'FAIL: {name}: row count or duplicate keys'
    if set(a.columns) != set(b.columns):
        return f'FAIL: {name}: different columns'
    issues = []
    for col in a.columns:
        if 'runtime' in col.lower():
            continue
        if pd.api.types.is_numeric_dtype(a[col]) and pd.api.types.is_numeric_dtype(b[col]):
            same = np.isclose(a[col], b[col], atol=ATOL, rtol=0, equal_nan=False)
        else:
            same = a[col].eq(b[col]).to_numpy()
        if not same.all():
            issues.append(f'{col}: {(~same).sum()} mismatches')
    return f'FAIL: {name}: ' + '; '.join(issues) if issues else f'PASS: {name} ({count} rows)'


def main():
    """Run both evaluation notebooks and compare against untouched originals."""
    root = Path(__file__).resolve().parent
    lines = ['Numerical reproducibility (absolute tolerance 0.000001; runtime excluded)']
    with tempfile.TemporaryDirectory() as tmp:
        project = Path(tmp) / 'project'
        shutil.copytree(root, project, ignore=shutil.ignore_patterns('.git', '__pycache__', '.pytest_cache'))
        for name in SPECS:
            (project / 'results' / name).unlink(missing_ok=True)
        for prefix in ('05_', '06_'):
            path, = (project / 'notebooks').glob(prefix + '*.ipynb')
            print(f'Running {path.name} ...', flush=True)
            nb = nbformat.read(path, as_version=4)
            NotebookClient(nb, timeout=7200, kernel_name='python3', resources={'metadata': {'path': str(path.parent)}}).execute()
            print(f'Execution PASS: {path.name}', flush=True)
        # Notebook 05 displays its tuning summary but does not export it.
        tuning = pd.read_csv(project / 'results/parameter_tuning.csv')
        summary = tuning.groupby(['algorithm', 'setting', 'cities']).distance.agg(['mean', 'std']).reset_index()
        summary['relative'] = summary['mean'] / summary.groupby(['algorithm', 'cities'])['mean'].transform('min')
        summary.to_csv(project / 'results/parameter_tuning_summary.csv', index=False)
        for name, (keys, count) in SPECS.items():
            line = compare(name, pd.read_csv(root / 'results' / name), pd.read_csv(project / 'results' / name), keys, count)
            lines.append(line)
            print(line, flush=True)
    passed = all(line.startswith('PASS:') for line in lines[1:])
    lines.append('OVERALL: ' + ('PASS' if passed else 'FAIL'))
    (root / 'numerical_verification.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(lines[-1], flush=True)
    return 0 if passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
