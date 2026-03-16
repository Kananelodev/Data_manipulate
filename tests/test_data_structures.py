import pytest
from data_structures import (
    pair_coordinates,
    count_occurrences,
    find_common_skills,
    flatten_schedule,
    sliding_window_sum,
    group_by_province,
)


class TestPairCoordinates:
    @pytest.mark.parametrize(
        "x_vals, y_vals, expected",
        [
            ([12, 15, 18], [45, 48, 51], [(12, 45), (15, 48), (18, 51)]),
            ([], [], []),
            ([1], [2], [(1, 2)]),
            ([1, 2, 3], [4, 5, 6], [(1, 4), (2, 5), (3, 6)]),
        ],
    )
    def test_pair_coordinates_normal(self, x_vals, y_vals, expected):
        assert pair_coordinates(x_vals, y_vals) == expected

    def test_pair_coordinates_unequal_length(self):
        with pytest.raises(ValueError):
            pair_coordinates([1, 2], [1])


class TestCountOccurrences:
    @pytest.mark.parametrize(
        "items, expected",
        [
            (["Bafana", "Soccer", "Bafana", "Goals", "Soccer", "Bafana"], {"Bafana": 3, "Soccer": 2, "Goals": 1}),
            ([], {}),
            (["a"], {"a": 1}),
            (["a", "a", "a"], {"a": 3}),
            (["a", "b", "c"], {"a": 1, "b": 1, "c": 1}),
        ],
    )
    def test_count_occurrences(self, items, expected):
        assert count_occurrences(items) == expected


class TestFindCommonSkills:
    @pytest.mark.parametrize(
        "applicants, expected",
        [
            (
                {
                    "Lerato": ["Python", "SQL", "Git", "Docker"],
                    "Thabo": ["Python", "SQL", "Java", "Git"],
                    "Nandi": ["Python", "SQL", "Git", "React"]
                },
                {"Python", "SQL", "Git"}
            ),
            ({}, set()),
            ({"A": ["x"], "B": ["x"]}, {"x"}),
            ({"A": ["x"], "B": ["y"]}, set()),
            ({"A": ["x", "y"], "B": ["x"], "C": ["x", "z"]}, {"x"}),
        ],
    )
    def test_find_common_skills(self, applicants, expected):
        assert find_common_skills(applicants) == expected


class TestFlattenSchedule:
    @pytest.mark.parametrize(
        "schedule, expected",
        [
            ([["Maths", "English"], ["Science", "History"], ["Art", "PE", "Coding"]], ["Maths", "English", "Science", "History", "Art", "PE", "Coding"]),
            ([], []),
            ([[]], []),
            ([[1, 2], [3]], [1, 2, 3]),
            ([[], [1], []], [1]),
        ],
    )
    def test_flatten_schedule(self, schedule, expected):
        assert flatten_schedule(schedule) == expected


class TestSlidingWindowSum:
    @pytest.mark.parametrize(
        "numbers, window_size, expected",
        [
            ([2, 4, 6, 8, 10], 3, [12, 18, 24]),
            ([1, 2, 3, 4], 2, [3, 5, 7]),
            ([5], 1, [5]),
            ([1, 2, 3], 3, [6]),
            ([], 1, []),
        ],
    )
    def test_sliding_window_sum_normal(self, numbers, window_size, expected):
        assert sliding_window_sum(numbers, window_size) == expected

    def test_sliding_window_sum_window_too_large(self):
        with pytest.raises(ValueError):
            sliding_window_sum([1, 2], 3)


class TestGroupByProvince:
    @pytest.mark.parametrize(
        "cities, expected",
        [
            (
                [
                    {"city": "Durban", "province": "KwaZulu-Natal"},
                    {"city": "Pietermaritzburg", "province": "KwaZulu-Natal"},
                    {"city": "Bloemfontein", "province": "Free State"},
                    {"city": "Welkom", "province": "Free State"},
                    {"city": "Polokwane", "province": "Limpopo"}
                ],
                {
                    "KwaZulu-Natal": ["Durban", "Pietermaritzburg"],
                    "Free State": ["Bloemfontein", "Welkom"],
                    "Limpopo": ["Polokwane"]
                }
            ),
            ([], {}),
            ([{"city": "A", "province": "P"}], {"P": ["A"]}),
            ([{"city": "A", "province": "P"}, {"city": "B", "province": "P"}], {"P": ["A", "B"]}),
        ],
    )
    def test_group_by_province(self, cities, expected):
        assert group_by_province(cities) == expected