
from pathlib import Path
from src.matcher.data_gen import generate_data


def test_reproducibility(tmp_path):
    dir1 = tmp_path / "run1"
    dir2 = tmp_path / "run2"

    generate_data(seed=42, output_dir=dir1)
    generate_data(seed=42, output_dir=dir2)

    files = ["candidates.csv", "jobs.csv", "applications.csv"]

    for filename in files:
        file1 = (dir1 / filename).read_bytes()
        file2 = (dir2 / filename).read_bytes()
        assert file1 == file2


def test_record_counts(tmp_path):
    candidates, jobs, applications = generate_data(
        seed=42, output_dir=tmp_path
    )

    assert len(candidates) == 300
    assert len(jobs) == 60
    assert len(applications) == 1200
