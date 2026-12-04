import modules.database as database


def test_database_initialization(tmp_path, monkeypatch):

    monkeypatch.setattr(
        database,
        "DB_PATH",
        tmp_path / "test.db"
    )

    database.initialize_database()

    history = database.get_history()

    assert history == []


def test_save_history(tmp_path, monkeypatch):

    monkeypatch.setattr(
        database,
        "DB_PATH",
        tmp_path / "test.db"
    )

    database.initialize_database()

    database.save_history({
        "ip": "8.8.8.8",
        "country": "United States",
        "isp": "Google",
        "threat_status": "low_risk"
    })

    history = database.get_history()

    assert len(history) == 1
    assert history[0]["ip"] == "8.8.8.8"
