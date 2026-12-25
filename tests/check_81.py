# SPDX-FileCopyrightText: Copyright (c) 2020-2026 Objectionary
# SPDX-License-Identifier: MIT

"""Check that EO Prim ignores self-loops when selecting its initial edge."""

from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[1]
for arguments, expected in [
    (['0', '0', '5'], 'MST:'),
    (['0', '0', '1', '0', '1', '5'], 'MST: (0 1 - 5)'),
    (['0', '1', '5', '0', '0', '1'], 'MST: (0 1 - 5)'),
    (['0', '0', '1', '0', '0', '2'], 'MST:'),
    (['0', '1', '5', '1', '2', '3'], 'MST: (1 2 - 3) (0 1 - 5)'),
]:
    result = subprocess.run(
        ['java', '-Xss64M', '-Xmx8G', '-jar', str(root / 'target/eo/prim/eoc.jar'),
         'prim.primApp', *arguments],
        cwd=root / 'src/eo', capture_output=True, text=True, timeout=30,
    )
    assert result.returncode == 0, (arguments, result.stderr)
    assert result.stdout.strip() == expected, (arguments, result.stdout, result.stderr)
