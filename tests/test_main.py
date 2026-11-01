import datetime
import sys

from wt_test_uv import main


def test_date_flag_prints_today(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["wt-test-uv", "--date"])
    main()
    assert capsys.readouterr().out.strip() == datetime.date.today().isoformat()
