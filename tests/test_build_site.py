"""Tests for hummbl-alignment static Cloudflare Pages site build."""

import json
from pathlib import Path


def test_build_artifacts_exist():
    root = Path(__file__).resolve().parent.parent
    public = root / "public"
    assert public.is_dir(), "public directory must exist"
    assert (public / "index.html").is_file(), "index.html must exist"
    assert (public / "_headers").is_file(), "_headers must exist"
    assert (public / "favicon.svg").is_file(), "favicon.svg must exist"
    assert (root / "wrangler.toml").is_file(), "wrangler.toml must exist"
    assert (root / ".github" / "workflows" / "deploy-pages.yml").is_file(), "deploy-pages.yml must exist"


def test_no_external_dependencies():
    root = Path(__file__).resolve().parent.parent
    html = (root / "public" / "index.html").read_text(encoding="utf-8")
    assert "<!DOCTYPE html>" in html
    assert "HUMMBL Alignment" in html
    assert "https://cdn." not in html
    assert "https://cdnjs." not in html
    assert "https://unpkg." not in html
    assert "https://cdn.jsdelivr.net" not in html
    assert "https://fonts.googleapis.com" not in html


def test_api_endpoints_validity():
    root = Path(__file__).resolve().parent.parent
    api_dir = root / "public" / "api"
    assert api_dir.is_dir(), "api directory must exist"

    # primitives.json
    with open(api_dir / "primitives.json", "r", encoding="utf-8") as f:
        primitives = json.load(f)
    assert isinstance(primitives, list)
    assert len(primitives) == 4
    for p in primitives:
        assert "name" in p
        assert "threshold" in p
        assert "action" in p

    # failure_modes.json
    with open(api_dir / "failure_modes.json", "r", encoding="utf-8") as f:
        failures = json.load(f)
    assert isinstance(failures, list)
    assert len(failures) >= 4
    for f in failures:
        assert "code" in f
        assert "tripwire" in f

    # probes.json
    with open(api_dir / "probes.json", "r", encoding="utf-8") as f:
        probes = json.load(f)
    assert isinstance(probes, list)
    assert len(probes) >= 3

    # alignment_schema.json
    with open(api_dir / "alignment_schema.json", "r", encoding="utf-8") as f:
        schema = json.load(f)
    assert schema.get("title") == "HUMMBL Alignment Audit Record"


def test_wrangler_config():
    root = Path(__file__).resolve().parent.parent
    wrangler = (root / "wrangler.toml").read_text(encoding="utf-8")
    assert 'pages_build_output_dir = "public"' in wrangler
    assert 'name = "hummbl-alignment"' in wrangler
