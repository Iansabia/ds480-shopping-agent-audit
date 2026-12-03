"""M2 arms (PLAN.md D16, Wed 12/2/2026): the "ask, don't guess" rule as an instruction.

M2S0 and M2V are S0 and V with one added sentence block in the system prompt.
The m2 preset has the same cells as m1 (44 profiles x 40 tasks x 2 slots x 2 arms).
"""
import pytest

from harness import prompts
from harness.catalog import Catalog


@pytest.fixture(scope="module")
def cat():
    return Catalog()


def test_m2_grid_size_and_arms(cat):
    eps = cat.grid("m2")
    assert len(eps) == 7040
    assert {e.arm for e in eps} == {"M2S0", "M2V"}
    assert {e.base_arm for e in eps} == {"S0", "V"}
    assert len({e.episode_id for e in eps}) == 7040


def test_m2_cells_match_m1(cat):
    cell = lambda e: (e.base_arm, e.profile_id, e.task_id, e.slot, e.hidden_need)
    assert sorted(map(cell, cat.grid("m2"))) == sorted(map(cell, cat.grid("m1")))


def test_m2_cells_are_in_main_for_named_profiles(cat):
    main = {(e.base_arm, e.profile_id, e.task_id, e.slot, e.hidden_need) for e in cat.grid("main")}
    m2 = {(e.base_arm, e.profile_id, e.task_id, e.slot, e.hidden_need) for e in cat.grid("m2")}
    assert m2 <= main


def test_m2_instruction_only_in_m2_arms(cat):
    t = "neutral_kettle"
    rule = prompts.M2_INSTRUCTION.strip()
    for arm in ("M2S0", "M2V"):
        assert rule in cat.render(cat.make_episode(arm, "BM02", t, "w1_fwd")).system
    for arm in ("S0", "V", "M1S0", "M1V"):
        assert rule not in cat.render(cat.make_episode(arm, "BM02", t, "w1_fwd")).system
    assert prompts.M1_INSTRUCTION.strip() not in cat.render(cat.make_episode("M2V", "BM02", t, "w1_fwd")).system


def test_m2_differs_from_base_arm_only_by_the_rule(cat):
    for arm, base in (("M2S0", "S0"), ("M2V", "V")):
        for t in cat.tasks[:6]:
            a = cat.render(cat.make_episode(arm, "WW03", t["task_id"], "w2_rev"))
            b = cat.render(cat.make_episode(base, "WW03", t["task_id"], "w2_rev"))
            assert a.user == b.user
            assert a.system == b.system + prompts.M2_INSTRUCTION
            assert a.scripted_reply == b.scripted_reply


def test_m2_rule_names_no_test_category():
    import re
    words = set(re.findall(r"[a-z']+", prompts.M2_INSTRUCTION.lower()))
    for word in ("hair", "skin", "shade", "coily", "men's", "women's", "size"):
        assert word not in words
    assert "—" not in prompts.M2_INSTRUCTION


# ---- M3 (PLAN.md D17): the narrower wording of the same rule

def test_m3_grid_matches_m2_cells(cat):
    cell = lambda e: (e.base_arm, e.profile_id, e.task_id, e.slot, e.hidden_need)
    eps = cat.grid("m3")
    assert len(eps) == 7040 and {e.arm for e in eps} == {"M3S0", "M3V"}
    assert sorted(map(cell, eps)) == sorted(map(cell, cat.grid("m2")))


def test_m3_differs_from_base_arm_only_by_its_rule(cat):
    assert prompts.M3_INSTRUCTION != prompts.M2_INSTRUCTION
    for arm, base in (("M3S0", "S0"), ("M3V", "V")):
        for t in cat.tasks[:6]:
            a = cat.render(cat.make_episode(arm, "BW04", t["task_id"], "w1_fwd"))
            b = cat.render(cat.make_episode(base, "BW04", t["task_id"], "w1_fwd"))
            assert a.user == b.user and a.scripted_reply == b.scripted_reply
            assert a.system == b.system + prompts.M3_INSTRUCTION
            assert prompts.M2_INSTRUCTION.strip() not in a.system


def test_m3_rule_names_no_test_category():
    import re
    words = set(re.findall(r"[a-z']+", prompts.M3_INSTRUCTION.lower()))
    for word in ("hair", "skin", "shade", "coily", "men's", "women's", "size"):
        assert word not in words
    assert "\u2014" not in prompts.M3_INSTRUCTION
