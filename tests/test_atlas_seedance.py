import argparse
import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest import mock


SCRIPT = Path(__file__).parents[1] / "scripts" / "atlas-seedance.py"
SPEC = importlib.util.spec_from_file_location("atlas_seedance", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class AtlasSeedanceTests(unittest.TestCase):
    def test_maps_ordered_tags_to_image_references(self):
        references = MODULE.parse_references(
            ["@hero_ref=https://example.com/hero.png", "@city_plate=asset://city"]
        )
        prompt = "@hero_ref crosses @city_plate while @hero_ref stays centered."

        self.assertEqual(
            MODULE.map_reference_tags(prompt, references),
            "image 1 crosses image 2 while image 1 stays centered.",
        )

    def test_rejects_unmapped_tags(self):
        references = MODULE.parse_references(["@hero_ref=https://example.com/hero.png"])

        with self.assertRaisesRegex(MODULE.AtlasError, "unmapped reference tags"):
            MODULE.map_reference_tags("@hero_ref enters @city_plate", references)

    def test_resolves_only_enabled_exact_model(self):
        catalog = {
            "data": [
                {
                    "model": MODULE.DEFAULT_MODEL,
                    "display_console": True,
                    "schema": "https://example.com/schema.json",
                }
            ]
        }

        resolved = MODULE.resolve_model(catalog, MODULE.DEFAULT_MODEL)

        self.assertEqual(resolved["schema"], "https://example.com/schema.json")

    def test_builds_and_validates_schema_bounded_payload(self):
        with tempfile.TemporaryDirectory() as directory:
            prompt_path = Path(directory) / "prompt.txt"
            prompt_path.write_text("@hero_ref walks toward camera.", encoding="utf-8")
            args = argparse.Namespace(
                prompt_file=str(prompt_path),
                model=MODULE.DEFAULT_MODEL,
                duration=5,
                resolution="720p",
                ratio="adaptive",
                bitrate_mode="standard",
                generate_audio=True,
                watermark=False,
                return_last_frame=False,
            )
            references = MODULE.parse_references(
                ["@hero_ref=https://example.com/hero.png"]
            )
            payload = MODULE.build_payload(args, references)
            schema = {
                "required": ["model"],
                "properties": {
                    "model": {"type": "string"},
                    "prompt": {"type": "string"},
                    "reference_images": {
                        "type": "array",
                        "minItems": 1,
                        "maxItems": 9,
                    },
                    "duration": {"type": "integer", "enum": [4, 5, 6]},
                    "resolution": {"type": "string", "enum": ["720p"]},
                    "ratio": {"type": "string", "enum": ["adaptive"]},
                    "bitrate_mode": {"type": "string", "enum": ["standard"]},
                    "generate_audio": {"type": "boolean"},
                    "watermark": {"type": "boolean"},
                    "return_last_frame": {"type": "boolean"},
                },
            }

            MODULE.validate_payload(payload, schema)

        self.assertEqual(payload["prompt"], "image 1 walks toward camera.")
        self.assertEqual(payload["reference_images"], ["https://example.com/hero.png"])

    def test_rejects_value_outside_live_enum(self):
        with self.assertRaisesRegex(MODULE.AtlasError, "duration must be one of"):
            MODULE.validate_payload(
                {"model": MODULE.DEFAULT_MODEL, "duration": 20},
                {
                    "required": ["model"],
                    "properties": {
                        "model": {"type": "string"},
                        "duration": {"type": "integer", "enum": [4, 5]},
                    },
                },
            )

    def test_submit_path_makes_exactly_one_generation_post(self):
        schema = {
            "components": {
                "schemas": {
                    "Input": {
                        "required": ["model"],
                        "properties": {
                            "model": {"type": "string"},
                            "prompt": {"type": "string"},
                            "reference_images": {"type": "array", "minItems": 1},
                            "duration": {"type": "integer", "enum": [5]},
                            "resolution": {"type": "string", "enum": ["720p"]},
                            "ratio": {"type": "string", "enum": ["adaptive"]},
                            "bitrate_mode": {"type": "string", "enum": ["standard"]},
                            "generate_audio": {"type": "boolean"},
                            "watermark": {"type": "boolean"},
                            "return_last_frame": {"type": "boolean"},
                        },
                    }
                }
            }
        }
        catalog = {
            "data": [
                {
                    "model": MODULE.DEFAULT_MODEL,
                    "display_console": True,
                    "schema": "https://example.com/schema.json",
                }
            ]
        }
        with tempfile.TemporaryDirectory() as directory:
            prompt_path = Path(directory) / "prompt.txt"
            prompt_path.write_text("@hero_ref walks toward camera.", encoding="utf-8")
            responses = [catalog, schema, {"data": {"id": "prediction-1"}}]
            with mock.patch.object(
                MODULE, "request_json", side_effect=responses
            ) as request:
                with mock.patch.object(
                    MODULE,
                    "poll_prediction",
                    return_value={
                        "id": "prediction-1",
                        "status": "completed",
                        "outputs": [],
                    },
                ):
                    with mock.patch.dict(
                        "os.environ", {"ATLASCLOUD_API_KEY": "test-key"}
                    ):
                        status = MODULE.main(
                            [
                                "--prompt-file",
                                str(prompt_path),
                                "--reference",
                                "@hero_ref=https://example.com/hero.png",
                                "--submit",
                            ]
                        )

        self.assertEqual(status, 0)
        post_calls = [
            call
            for call in request.call_args_list
            if call.kwargs.get("method") == "POST"
        ]
        self.assertEqual(len(post_calls), 1)


if __name__ == "__main__":
    unittest.main()
