import json
import os
import tempfile
import unittest
from unittest.mock import patch

import generate_daily_problem as generator


class ParseProblemResponseTests(unittest.TestCase):
    def test_accepts_unescaped_control_characters_in_content(self):
        response = '{"tag":"array","filename":"can_place_flowers.py","content":"def solve():\n    pass"}'

        problem = generator.parse_problem_response(response)

        self.assertEqual(problem["content"], "def solve():\n    pass")

    def test_removes_repeated_tag_directory_from_filename(self):
        response = json.dumps({
            "tag": "array",
            "filename": "array/can_place_flowers.py",
            "content": "def solve():\n    pass",
        })

        problem = generator.parse_problem_response(response)

        self.assertEqual(problem["filename"], "can_place_flowers.py")

    def test_rejects_paths_that_escape_or_nest_beyond_the_tag_directory(self):
        response = json.dumps({
            "tag": "array",
            "filename": "../outside.py",
            "content": "starter",
        })

        with self.assertRaises(ValueError):
            generator.parse_problem_response(response)


class GenerateProblemTests(unittest.TestCase):
    def test_invalid_json_falls_back_to_the_next_model(self):
        valid_response = json.dumps({
            "tag": "array",
            "filename": "can_place_flowers.py",
            "content": "starter",
        })
        responses = [
            type("Response", (), {"text": "not json"})(),
            type("Response", (), {"text": '{"tag":"array","filename":"bad.py","content":7}'})(),
            type("Response", (), {"text": valid_response})(),
        ]
        endpoints = [("AI Studio", object(), ["first-model", "second-model", "third-model"])]

        with patch.object(generator, "call_gemini", side_effect=responses):
            problem, model, tier, attempts = generator.generate_problem(endpoints, "prompt")

        self.assertEqual(problem["filename"], "can_place_flowers.py")
        self.assertEqual((model, tier, attempts), ("third-model", "AI Studio", 3))


class AvailableFilepathTests(unittest.TestCase):
    def test_repeated_generations_do_not_overwrite_variations(self):
        current_directory = os.getcwd()
        with tempfile.TemporaryDirectory() as temporary_directory:
            try:
                os.chdir(temporary_directory)
                os.makedirs("array")
                for filename in (
                    "can_place_flowers.py",
                    "can_place_flowers_variation.py",
                ):
                    with open(os.path.join("array", filename), "w", encoding="utf-8") as file:
                        file.write("existing")

                filepath = generator.get_available_filepath("array", "can_place_flowers.py")

                self.assertEqual(
                    filepath,
                    os.path.join("array", "can_place_flowers_variation_2.py"),
                )
            finally:
                os.chdir(current_directory)


if __name__ == "__main__":
    unittest.main()
