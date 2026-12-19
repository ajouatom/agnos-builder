#!/usr/bin/env python3
"""No modem access. Exercise the packaged function against mock AT and model data."""
import ast
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, mock_open

source = Path(__file__).resolve().parents[1] / "userspace/root/usr/comma/modem.py"
tree = ast.parse(source.read_text())
method, = [fn for fn in ast.walk(tree) if isinstance(fn, ast.FunctionDef) and fn.name == '_configure_modem']
for model in ('tici', 'tizi', 'mici', '', None):
  for version in ('EC20-test', 'EG25-test', 'other'):
    ns = {'open': mock_open(read_data=f'comma {model}\x00') if model else Mock(side_effect=OSError)}
    exec(compile(ast.Module(body=[method], type_ignores=[]), str(source), 'exec'), ns)
    modem = SimpleNamespace(_at=Mock())
    ns['_configure_modem'](modem, version)
    commands = [args[0][0] for args in modem._at.call_args_list]
    assert ('AT+QSIMDET=1,0' in commands) == (model == 'tizi' and version != 'other')
    assert ('AT+QSIMSTAT=1' in commands) == (model == 'tizi' and version != 'other')
    assert bool(commands) == (version != 'other')
print("Carrot EC20/EG25 SIM hot-swap checks passed")
