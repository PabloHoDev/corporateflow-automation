from src.utils import paths


def test_directories_live_inside_the_project():

    for diretorio in (
        paths.CONFIG_DIR,
        paths.INPUT_DIR,
        paths.OUTPUT_DIR,
        paths.BACKUP_DIR,
        paths.LOG_DIR,
        paths.DOCS_DIR,
    ):
        assert diretorio.parent == paths.PROJECT_ROOT


def test_project_root_contains_the_source_code():

    assert (paths.PROJECT_ROOT / "src" / "utils" / "paths.py").is_file()
