from src.services.file_service import FileService


def test_should_discover_supported_files(tmp_path):

    for nome in ("planilha.xlsx", "antiga.XLS", "dados.csv", "notas.txt"):
        (tmp_path / nome).write_text("x")
    (tmp_path / "subpasta.xlsx").mkdir()

    files = FileService().discover_files(tmp_path)

    assert sorted(f.file_name for f in files) == [
        "antiga.XLS",
        "dados.csv",
        "planilha.xlsx",
    ]
    assert {f.extension for f in files} == {".xls", ".csv", ".xlsx"}
    assert all(f.status == "DISCOVERED" for f in files)
