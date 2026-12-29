"""Simple contract test verifying the SmiteSource parser stays compatible."""

from scraper import SmiteSourceScraper


def main():
    s = SmiteSourceScraper()
    gd = s.get_all_builds("vulcan", max_detail_fetches=2)
    assert gd is not None, "get_all_builds('vulcan') returned None"
    assert len(gd.builds) > 5, f"Expected >5 vulcan builds, got {len(gd.builds)}"

    for b in gd.builds[:5]:
        assert b.title, "Build missing title"
        assert b.patch, "Build missing patch"
        assert b.final_items, f"Build '{b.title}' missing final_items"

    abil_full = [b for b in gd.builds if len(b.ability_priority) == 20]
    assert len(abil_full) >= 1, "Expected at least 1 build with 20 ability_priority entries"

    special_builds = [b for b in gd.builds if getattr(b, "special_equipment", None)]
    assert len(special_builds) >= 1, "Expected at least 1 Vulcan build with special_equipment"

    print(
        f"CONTRACT TEST PASSED: {len(gd.builds)} builds, "
        f"{len(abil_full)} with 20 ability levels, "
        f"{len(special_builds)} with special_equipment."
    )


if __name__ == "__main__":
    main()
