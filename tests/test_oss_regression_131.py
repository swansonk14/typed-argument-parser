from typing import Literal

import pytest

from tap import Tap


def test_dashed_aliases_keep_class_argument_metadata() -> None:
    class DebugOptions(Tap):
        debug_levels: list[Literal[1, 2]] = [1]  # Levels to print

        def configure(self) -> None:
            self.add_argument("-d", "--debug-levels", nargs="+")

    parser = DebugOptions()
    assert "Levels to print" in parser.format_help()
    assert parser.parse_args([]).debug_levels == [1]
    assert DebugOptions().parse_args(["-d", "2", "1"]).debug_levels == [2, 1]
    assert DebugOptions().parse_args(["--debug-levels", "2"]).debug_levels == [2]
    with pytest.raises(SystemExit):
        DebugOptions().parse_args(["-d", "3"])
    with pytest.raises(SystemExit):
        DebugOptions().parse_args(["-d"])
