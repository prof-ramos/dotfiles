import os, subprocess, tempfile, unittest
from pathlib import Path
REPO=Path(__file__).resolve().parents[1]
class BootstrapTests(unittest.TestCase):
 def run_boot(self,*args,fail=False):
  with tempfile.TemporaryDirectory() as td:
   t=Path(td); bin=t/'bin';bin.mkdir(); log=t/'calls'
   for name in ['brew','xcode-select']:
    f=bin/name; f.write_text('#!/bin/sh\necho "$0 $*" >> "$CALLS"\n'+('exit 9\n' if fail and name=='brew' else 'exit 0\n'));f.chmod(0o755)
   env=dict(os.environ,HOME=td,PATH=str(bin)+':'+os.environ['PATH'],CALLS=str(log))
   r=subprocess.run(['/bin/zsh','-f',str(REPO/'bootstrap.sh'),*args],env=env,capture_output=True,text=True)
   return r,log.read_text() if log.exists() else ''
 def test_help_has_no_effect(self):
  r,c=self.run_boot();self.assertEqual(r.returncode,0,r.stderr);self.assertIn('--stage',r.stdout);self.assertEqual(c,'')
 def test_all_does_not_select_optional_modules(self):
  r,c=self.run_boot('--stage','all','--dry-run');self.assertEqual(r.returncode,0,r.stderr);self.assertNotIn('/modules/',r.stdout);self.assertEqual(c,'')
 def test_invalid_module_fails_before_install(self):
  r,c=self.run_boot('--stage','apps','--module','../../etc');self.assertNotEqual(r.returncode,0);self.assertEqual(c,'')
 def test_apps_failure_stops_later_stages(self):
  r,c=self.run_boot('--stage','all',fail=True);self.assertNotEqual(r.returncode,0);self.assertIn('brew',c);self.assertNotIn('Concluído',r.stdout)


class PersonalAppsTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.apps = self.root / "Applications"
        self.home = self.root / "home"
        self.apps.mkdir()
        self.home.mkdir()
        tools = self.root / "tools"
        tools.mkdir()
        for name in ("brew", "xcode-select", "curl", "sudo", "hdiutil"):
            stub = tools / name
            code = "exit 0" if name in ("brew", "xcode-select") else "echo blocked-$0 >&2; exit 9"
            stub.write_text("#!/bin/sh\n" + code + "\n")
            stub.chmod(0o755)
        self.env = dict(HOME=str(self.home), PATH=f"{tools}:/usr/bin:/bin")
        script = (REPO / "scripts/apps.sh").read_text()
        # Redirect only system applications. User installations resolve via HOME.
        import re
        self.script = self.root / "apps.sh"
        self.script.write_text(re.sub(r"(?<!\$HOME)/Applications/", str(self.apps) + "/", script))

    def run_apps(self):
        return subprocess.run(
            ["/bin/zsh", "-f", str(self.script), "personal"],
            env=self.env, capture_output=True, text=True,
        )

    def make_app(self, bundle):
        import plistlib
        binary = bundle / "Contents/MacOS/program"
        binary.parent.mkdir(parents=True, exist_ok=True)
        binary.write_text("#!/bin/sh\n")
        binary.chmod(0o755)
        (bundle / "Contents/Info.plist").write_bytes(
            plistlib.dumps({"CFBundleExecutable": binary.name}, fmt=plistlib.FMT_BINARY)
        )
        return binary

    def test_incomplete_apps_are_preserved_until_repaired(self):
        web = self.apps / "WebPKI.app"
        chat = self.apps / "agentes.chat.app"
        web.mkdir()
        chat.mkdir()
        for bundle in (web, chat):
            with self.subTest(bundle=bundle.name):
                result = self.run_apps()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(bundle.name, result.stderr)
                self.assertNotIn("blocked-", result.stderr)
                self.assertTrue(bundle.is_dir())
                binary = self.make_app(bundle)
                binary.chmod(0o644)
                result = self.run_apps()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(bundle.name, result.stderr)
                self.assertNotIn("blocked-", result.stderr)
                binary.chmod(0o755)
        result = self.run_apps()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_skip_user_install_and_fetch_only_missing_apps(self):
        self.make_app(self.apps / "WebPKI.app")
        missing = self.run_apps()
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn("blocked-", missing.stderr)
        self.assertIn("/curl", missing.stderr)
        self.make_app(self.home / "Applications/agentes.chat.app")
        result = self.run_apps()
        self.assertEqual(result.returncode, 0, result.stderr)
