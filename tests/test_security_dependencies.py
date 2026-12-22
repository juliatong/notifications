from importlib.metadata import version

from packaging.version import Version


def test_urllib3_meets_security_floor():
    # 2.8.0 is the first release fixing CVE-2026-97689 and CVE-2026-97687.
    assert Version(version("urllib3")) >= Version("2.8.0")
