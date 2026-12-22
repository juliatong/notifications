from importlib.metadata import version

from packaging.version import Version


def test_pyyaml_version_includes_security_fixes():
    assert Version(version("PyYAML")) >= Version("5.4")
