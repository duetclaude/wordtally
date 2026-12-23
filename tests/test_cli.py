import tempfile
from pathlib import Path
import pytest
from tally.cli import main


class TestCLIIntegration:
    """Integration tests for the CLI."""

    def test_cli_simple_word_count(self, capsys):
        """Test CLI outputs total word count for a file."""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write("the quick brown fox")
            temp_path = f.name
        try:
            result = main([temp_path])
            assert result == 0
            captured = capsys.readouterr()
            assert captured.out.strip() == "4"
        finally:
            Path(temp_path).unlink()

    def test_cli_top_flag(self, capsys):
        """Test CLI --top flag outputs words and counts."""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write("foo bar foo baz bar foo")
            temp_path = f.name
        try:
            result = main([temp_path, "--top", "2"])
            assert result == 0
            captured = capsys.readouterr()
            lines = captured.out.strip().split('\n')
            assert len(lines) == 2
            assert "foo 3" in lines[0]
            assert "bar 2" in lines[1]
        finally:
            Path(temp_path).unlink()

    def test_cli_missing_file(self, capsys):
        """Test CLI exits with error for missing file."""
        with pytest.raises(SystemExit) as exc_info:
            main(["/nonexistent/file.txt"])
        assert exc_info.value.code != 0

    def test_cli_no_arguments(self, capsys):
        """Test CLI exits with error when no file is provided."""
        with pytest.raises(SystemExit) as exc_info:
            main([])
        assert exc_info.value.code != 0

    def test_cli_top_invalid_integer(self, capsys):
        """Test CLI exits with error when --top is not an integer."""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write("hello world")
            temp_path = f.name
        try:
            with pytest.raises(SystemExit) as exc_info:
                main([temp_path, "--top", "abc"])
            assert exc_info.value.code != 0
        finally:
            Path(temp_path).unlink()

    def test_cli_help(self, capsys):
        """Test --help flag displays usage."""
        with pytest.raises(SystemExit) as exc_info:
            main(["--help"])
        assert exc_info.value.code == 0
        captured = capsys.readouterr()
        assert "usage:" in captured.out.lower()
