from src.temperature_check import all_sensors_in_range


def test_all_in_range():
    assert all_sensors_in_range([68, 70, 72], 68, 72) is True


def test_one_out_of_range():
    assert all_sensors_in_range([68, 73, 70], 68, 72) is False


def test_empty_list():
    assert all_sensors_in_range([], 68, 72) is True
