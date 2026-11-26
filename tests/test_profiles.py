import unittest

from profiles import resolve_profiles, validate_profiles


class ProfileSelectionTests(unittest.TestCase):
    def test_new_install_keeps_three_profile_default(self):
        self.assertEqual(resolve_profiles({}), ["Profile 1", "Profile 2", "Profile 3"])

    def test_fresh_install_accepts_custom_counts(self):
        for count in (1, 2, 5, 10):
            with self.subTest(count=count):
                self.assertEqual(len(resolve_profiles({}, count=count)), count)

    def test_upgrade_from_three_to_five_preserves_named_profiles(self):
        previous = {"profiles": ["Work", "Personal", "Client"]}
        self.assertEqual(resolve_profiles(previous, count=5),
                         ["Work", "Personal", "Client", "Profile 4", "Profile 5"])
        self.assertEqual(previous["profiles"], ["Work", "Personal", "Client"])

    def test_named_additions_preserve_existing_order(self):
        previous = {"profiles": ["Work", "Personal", "Client"]}
        self.assertEqual(resolve_profiles(previous, additional=["Research", "Studio"]),
                         ["Work", "Personal", "Client", "Research", "Studio"])

    def test_existing_three_profile_config_is_reused(self):
        names = ["Work", "Personal", "Client"]
        self.assertEqual(resolve_profiles({"profiles": names}), names)

    def test_generated_names_avoid_case_insensitive_collisions(self):
        previous = {"profiles": ["profile 4", "Work", "Personal"]}
        self.assertEqual(resolve_profiles(previous, count=5),
                         ["profile 4", "Work", "Personal", "Profile 5", "Profile 6"])

    def test_smaller_count_changes_active_list(self):
        self.assertEqual(resolve_profiles({"profiles": ["One", "Two", "Three"]}, count=1), ["One"])

    def test_explicit_profile_list_replaces_active_selection(self):
        self.assertEqual(resolve_profiles({"profiles": ["Old"]}, names=["Work", "Client"]),
                         ["Work", "Client"])

    def test_duplicate_addition_is_rejected(self):
        with self.assertRaises(ValueError):
            resolve_profiles({"profiles": ["Work"]}, additional=["work"])

    def test_invalid_counts_are_rejected(self):
        for count in (0, -1):
            with self.subTest(count=count), self.assertRaises(ValueError):
                resolve_profiles({}, count=count)

    def test_empty_and_malformed_lists_are_rejected(self):
        for names in ([], None, "Work", [""], [" "], [1], ["Work", "work"]):
            with self.subTest(names=names), self.assertRaises(ValueError):
                validate_profiles(names)


if __name__ == "__main__":
    unittest.main()
