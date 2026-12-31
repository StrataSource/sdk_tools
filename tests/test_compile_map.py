import os
import runpy
import shutil
import sys
import tempfile
import unittest
from contextlib import chdir
from pathlib import Path
from unittest.mock import patch


class CompileMapTests(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = Path(tmp.name) / 'SDK Tools'
		self.script = self.root / 'sdk_tools/scripts/compile-map.py'
		self.script.parent.mkdir(parents=True)
		shutil.copyfile(Path(__file__).resolve().parents[1] / 'scripts/compile-map.py', self.script)
		self.map = self.root / 'maps/My Level.vmf'
		self.map.parent.mkdir()
		self.map.touch()

	def compile(self, *options):
		argv = [str(self.script), str(self.map), '--game', 'Test Game', *options]
		with chdir(self.root), patch.object(sys, 'argv', argv), patch('subprocess.run') as run:
			run.return_value.returncode = 0
			runpy.run_path(str(self.script), run_name='__main__')
			return run.call_args_list

	def test_compiler_paths_and_arguments_with_spaces(self):
		vbsp, vvis, vrad = self.compile('--threads', '2')
		platform = 'linux64' if sys.platform.startswith('linux') else 'win64'
		for call, tool in zip((vbsp, vvis, vrad), ('vbsp', 'vvis', 'vrad')):
			args = call.args[0]
			self.assertFalse(call.kwargs.get('shell', False))
			self.assertEqual(Path(args[0]), self.root / 'bin' / platform / tool)
			self.assertEqual(args[1:3], ['-game', 'Test Game'])
			self.assertEqual(args[-1], str(self.map if tool == 'vbsp' else self.map.with_suffix('.bsp')))
		vrad_args = vrad.args[0]
		self.assertEqual(vrad_args[vrad_args.index('-threads') + 1], '2')

	def test_vtune_path_is_a_single_argument(self):
		vtune = str(self.root / 'Intel Tools/vtune')
		with patch.dict(os.environ, VTUNE=vtune):
			vbsp, _, _ = self.compile('--profiler', 'vtune', '--profile-vbsp')
		self.assertEqual(vbsp.args[0][:3], [vtune, '-collect', 'hotspots'])
		self.assertEqual(Path(vbsp.args[0][3]).name, 'vbsp')

	def test_custom_command_keeps_shell_redirection(self):
		(self.root / 'mapconfig.toml').write_text(
			"""[custom]
steps = ["log"]
log = 'echo "$file" > compile.log'
""")
		command, = self.compile('--config', 'custom')
		self.assertTrue(command.kwargs['shell'])
		self.assertEqual(command.args[0], f'echo "{self.map}" > compile.log')
