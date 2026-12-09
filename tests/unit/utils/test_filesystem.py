from src.utils.filesystem import (
    ensure_directory_exists,
    file_exists,
    get_file_extension,
    get_file_size,
)


def test_should_create_directory(tmp_path):

    directory = tmp_path / "nova" / "pasta"

    ensure_directory_exists(directory)
    ensure_directory_exists(directory)  # chamar de novo não falha

    assert directory.is_dir()


def test_should_detect_existing_file(tmp_path):

    file = tmp_path / "test.txt"

    assert file_exists(file) is False

    file.write_text("example")

    assert file_exists(file) is True
    assert get_file_size(file) == 7


def test_should_return_lowercase_extension(tmp_path):

    assert get_file_extension(tmp_path / "Planilha.XLSX") == ".xlsx"
