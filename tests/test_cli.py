import pytest
from pathlib import Path
import tempfile
import subprocess
import sys
from io import StringIO
from unittest import mock

from tally.cli import main


class TestCLIIntegration:
    """Integration tests for the wordtally CLI."""
    
    @pytest.fixture
    def temp_file(self):
        """Create a temporary file for testing."""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write("hello world hello foo")
            temp_path = f.name
        yield temp_path
        # Cleanup
        Path(temp_path).unlink()
    
    def test_cli_word_count(self, temp_file, capsys):
        """Test basic word count output."""
        sys.argv = ["wordtally", temp_file]
        try:
            main()
        except SystemExit:
            pass
        captured = capsys.readouterr()
        assert "Total words" in captured.out
        assert "4" in captured.out
    
    def test_cli_top_n(self, temp_file, capsys):
        """Test --top N flag."""
        sys.argv = ["wordtally", temp_file, "--top", "2"]
        try:
            main()
        except SystemExit:
            pass
        captured = capsys.readouterr()
        assert "Top 2" in captured.out
        assert "hello: 2" in captured.out
    
    def test_cli_missing_file(self, capsys):
        """Test error handling for missing file."""
        sys.argv = ["wordtally", "/nonexistent/file.txt"]
        with pytest.raises(SystemExit) as exc_info:
            main()
        assert exc_info.value.code == 1
        captured = capsys.readouterr()
        assert "not found" in captured.out
    
    def test_cli_no_arguments(self, capsys):
        """Test error handling when no file is provided."""
        sys.argv = ["wordtally"]
        with pytest.raises(SystemExit) as exc_info:
            main()
        assert exc_info.value.code == 1
        captured = capsys.readouterr()
        assert "Usage" in captured.out
    
    def test_cli_whitespace_handling(self, capsys):
        """Test that whitespace is normalized in CLI output."""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write("hello  \n  world  \t  hello")
            temp_path = f.name
        try:
            sys.argv = ["wordtally", temp_path]
            try:
                main()
            except SystemExit:
                pass
            captured = capsys.readouterr()
            assert "Total words" in captured.out
            assert "3" in captured.out
        finally:
            Path(temp_path).unlink()
    
    def test_cli_top_n_with_whitespace(self, capsys):
        """Test --top N with whitespace-heavy input."""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write("foo  bar  foo  baz  foo")
            temp_path = f.name
        try:
            sys.argv = ["wordtally", temp_path, "--top", "1"]
            try:
                main()
            except SystemExit:
                pass
            captured = capsys.readouterr()
            assert "foo: 3" in captured.out
        finally:
            Path(temp_path).unlink()
    
    def test_cli_top_n_invalid_argument(self, capsys):
        """Test error handling for invalid --top argument."""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write("hello world")
            temp_path = f.name
        try:
            sys.argv = ["wordtally", temp_path, "--top", "invalid"]
            with pytest.raises(SystemExit) as exc_info:
                main()
            assert exc_info.value.code == 1
            captured = capsys.readouterr()
            assert "must be an integer" in captured.out
        finally:
            Path(temp_path).unlink()
