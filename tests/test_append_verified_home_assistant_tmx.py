import importlib.util
import json
from pathlib import Path
from xml.etree import ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "append_verified_home_assistant_tmx",
    ROOT / "scripts" / "append_verified_home_assistant_tmx.py",
)
append_tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(append_tool)


def entry(**overrides):
    value = {
        "key": "component::test::name",
        "key_id": "77",
        "translation_id": "42",
        "en": "Hue/Sat color",
        "sv": "Nyans-/mättnadsfärg",
        "verification_method": "Lokalise API read-back",
        "verified_date": "2026-11-28",
        "status": "saved-and-read-back",
        "source_revision": "abc123",
        "previous_review": "reviews/previous-candidates.json",
    }
    return value | overrides


def write_canonical(path, *, legacy=False):
    key_id = "" if legacy else '<prop type="lokalise-key-id">77</prop>'
    path.write_text(
        '<?xml version="1.0"?><tmx version="1.4"><body>'
        '<tu tuid="lokalise:42"><prop type="source">component::test::name</prop>'
        f"{key_id}<prop type=\"status\">verified-existing</prop>"
        '<tuv xml:lang="en"><seg>Hue/Sat color</seg></tuv>'
        '<tuv xml:lang="sv"><seg>Hue/Sat-färg</seg></tuv></tu>'
        '</body></tmx>',
        encoding="utf-8",
    )


def test_append_keeps_previous_review_metadata(tmp_path):
    canonical = tmp_path / "canonical.tmx"
    write_canonical(canonical)
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps([entry()]), encoding="utf-8")

    assert append_tool.append(canonical, manifest, write=True) == 1
    unit = ET.parse(canonical).find(".//tu")
    assert unit is not None
    assert unit.findtext("prop[@type='review-history']") == "reviews/previous-candidates.json"
    assert unit.findtext("prop[@type='source-revision']") == "abc123"
    assert unit.findtext("prop[@type='status']") == "saved-and-read-back"


def test_replaces_legacy_lokalise_tuid_without_key_id(tmp_path):
    canonical = tmp_path / "canonical.tmx"
    write_canonical(canonical, legacy=True)
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps([entry()]), encoding="utf-8")

    assert append_tool.append(canonical, manifest, write=True) == 1
    root = ET.parse(canonical)
    units = root.findall(".//tu")
    assert len(units) == 1
    assert units[0].get("tuid") == "lokalise:42"
    assert units[0].findtext("prop[@type='lokalise-key-id']") == "77"
    assert units[0].findtext("prop[@type='review-history']") == "reviews/previous-candidates.json"


def test_replaces_colliding_legacy_key_and_translation_id_without_duplicate_tuid(tmp_path):
    canonical = tmp_path / "canonical.tmx"
    canonical.write_text(
        '<?xml version="1.0"?><tmx version="1.4"><body>'
        '<tu tuid="lokalise:42"><prop type="source">component::old::name</prop>'
        '<tuv xml:lang="en"><seg>Old text</seg></tuv>'
        '<tuv xml:lang="sv"><seg>Gammal text</seg></tuv></tu>'
        '<tu tuid="lokalise:77"><prop type="source">component::test::name</prop>'
        '<prop type="lokalise-key-id">77</prop>'
        '<tuv xml:lang="en"><seg>Old test text</seg></tuv>'
        '<tuv xml:lang="sv"><seg>Äldre testtext</seg></tuv></tu>'
        '</body></tmx>',
        encoding="utf-8",
    )
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps([entry()]), encoding="utf-8")

    assert append_tool.append(canonical, manifest, write=True) == 1
    units = ET.parse(canonical).findall(".//tu")
    assert len(units) == 1
    assert units[0].get("tuid") == "lokalise:42"
    assert units[0].findtext("prop[@type='source']") == "component::test::name"
    assert units[0].findall("tuv")[1].findtext("seg") == "Nyans-/mättnadsfärg"


def test_replaces_reissued_translation_id_for_same_lokalise_key(tmp_path):
    canonical = tmp_path / "canonical.tmx"
    canonical.write_text(
        '<?xml version="1.0"?><tmx version="1.4"><body>'
        '<tu tuid="lokalise:99"><prop type="source">component::test::name</prop>'
        '<prop type="lokalise-key-id">77</prop>'
        '<tuv xml:lang="en"><seg>Hue/Sat color</seg></tuv>'
        '<tuv xml:lang="sv"><seg>Äldre färg</seg></tuv></tu>'
        '</body></tmx>',
        encoding="utf-8",
    )
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps([entry()]), encoding="utf-8")

    assert append_tool.append(canonical, manifest, write=True) == 1
    units = ET.parse(canonical).findall(".//tu")
    assert len(units) == 1
    assert units[0].get("tuid") == "lokalise:42"
    assert units[0].findtext("prop[@type='source']") == "component::test::name"
    assert units[0].findtext("prop[@type='lokalise-key-id']") == "77"
    assert units[0].findall("tuv")[1].findtext("seg") == "Nyans-/mättnadsfärg"


def test_reconciles_saved_after_text_into_existing_tmx_target(tmp_path):
    canonical = tmp_path / "canonical.tmx"
    canonical.write_text(
        '<?xml version="1.0"?><tmx version="1.4"><body>'
        '<tu tuid="lokalise:42"><prop type="source">component::test::name</prop>'
        '<prop type="status">saved-and-read-back</prop>'
        '<prop type="review-history">{"before":"Gammal text","after":"Korrigerad text"}</prop>'
        '<tuv xml:lang="en"><seg>Hue/Sat color</seg></tuv>'
        '<tuv xml:lang="sv"><seg>Gammal text</seg></tuv></tu>'
        '</body></tmx>',
        encoding="utf-8",
    )
    manifest = tmp_path / "manifest.json"
    manifest.write_text("[]", encoding="utf-8")

    assert append_tool.append(canonical, manifest, write=True) == 1
    unit = ET.parse(canonical).find(".//tu")
    assert unit is not None
    assert unit.findtext(
        "./tuv[@xml:lang='sv']/seg",
        namespaces={"xml": "http://www.w3.org/XML/1998/namespace"},
    ) == "Korrigerad text"


def test_append_preserves_json_escapes_in_multiline_review_history(tmp_path):
    canonical = tmp_path / "canonical.tmx"
    write_canonical(canonical)
    manifest = tmp_path / "manifest.json"
    before = "Vill du konfigurera {name}? \n \n*Se till att enheten är nära*"
    after = "Vill du konfigurera {name}?\n\n*Se till att enheten är nära*"
    history = json.dumps({"before": before, "after": after}, ensure_ascii=False)
    history = history.replace(" \\n", "\\u0020\\n")
    manifest.write_text(
        json.dumps([entry(sv=after, previous_review=history)], ensure_ascii=False),
        encoding="utf-8",
    )

    assert append_tool.append(canonical, manifest, write=True) == 1
    raw = canonical.read_text(encoding="utf-8")
    unit = ET.parse(canonical).find(".//tu")
    assert unit is not None
    restored = json.loads(unit.findtext("prop[@type='review-history']"))
    assert restored["before"] == before
    assert restored["after"] == after
    assert not any(line.endswith((" ", "\t")) for line in raw.splitlines())
