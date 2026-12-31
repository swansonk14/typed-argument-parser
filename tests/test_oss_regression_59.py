import pytest

from tap import Tap
from tap.utils import get_argument_name


def test_argument_name_precedence():
    class Parser(Tap):
        target_name: int = 0

        def configure(self):
            self.add_argument("-t", "--target", dest="target_name")

    assert Parser().parse_args(["-t", "7"]).target_name == 7

    class AliasParser(Tap):
        target_name: int = 0

        def configure(self):
            self.add_argument("-t", "--target", "--to", dest="target_name")

    assert AliasParser().parse_args(["--to", "7"]).target_name == 7
    assert AliasParser().parse_args([]).target_name == 0
    assert get_argument_name("-t", "--target", "--to") == "target"
    assert get_argument_name("-t", "-n") == "t"
    assert get_argument_name("target") == "target"
    with pytest.raises(ValueError):
        get_argument_name("target", "--target")
