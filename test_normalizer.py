
from src.matcher.taxonomy.normalizer import extract_skills


def test_python_alias():
    assert "python" in extract_skills("Python3 developer")["canonical_skills"]


def test_nodejs_alias():
    assert "nodejs" in extract_skills("NodeJS")["canonical_skills"]


def test_sklearn_alias():
    assert "scikit-learn" in extract_skills("sklearn")["canonical_skills"]


def test_cpp():
    assert "cpp" in extract_skills("C++ developer")["canonical_skills"]


def test_go():
    assert "go" in extract_skills("Golang developer")["canonical_skills"]


def test_google_false_positive():
    assert "go" not in extract_skills("Google Analytics")["canonical_skills"]


def test_good_false_positive():
    assert "go" not in extract_skills("good teamwork")["canonical_skills"]


def test_react_false_positive():
    assert "r" not in extract_skills("React developer")["canonical_skills"]


def test_empty_text():
    assert extract_skills("")["canonical_skills"] == []


def test_spaces():
    assert extract_skills("   ")["canonical_skills"] == []


def test_duplicates():
    result = extract_skills("Python Python Python")
    assert result["canonical_skills"].count("python") == 1


def test_case_insensitive():
    assert "python" in extract_skills("PYTHON")["canonical_skills"]


def test_postgresql_alias():
    assert "postgresql" in extract_skills("Postgres")["canonical_skills"]


def test_fastapi_alias():
    assert "fastapi" in extract_skills("Fast API")["canonical_skills"]


def test_docker():
    assert "docker" in extract_skills("Docker")["canonical_skills"]


def test_dotnet():
    assert "dotnet" in extract_skills(".NET developer")["canonical_skills"]


def test_sorted_skills():
    result = extract_skills("Python Docker React")
    assert result["canonical_skills"] == sorted(result["canonical_skills"])
