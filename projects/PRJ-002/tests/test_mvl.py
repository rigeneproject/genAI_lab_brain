"""Unit tests of the language: units as vectors, parsing, checking, rendering. Run from
projects/PRJ-002:  python -m pytest -q tests"""
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mvl.units import Q, parse_unit, DimensionError  # noqa: E402
from mvl import codec, formats as Fm, glossary as G, steno  # noqa: E402

GL = Fm.GLOSSARY


def test_units_are_vectors():
    s, d = parse_unit("kgCO2/kWh")
    assert d == (-2, -1, 2, 0, 1, 0)
    assert abs(Q.of(1, "kWh").to("J") - 3.6e6) < 1e-6
    assert parse_unit("W/K*K*day/yr*h/day")[1] == parse_unit("kWh/yr")[1]


def test_sum_of_different_dimensions_fails():
    with pytest.raises(DimensionError):
        Q.of(1, "eV") + Q.of(1, "nm")


def test_glossary_loads_and_rejects_bad_dimension():
    ents = dict(G.ENTRIES)
    ents["BRUS"] = dict(ents["BRUS"], formula="Eg + hb2m*pi**2/R*(1/me + 1/mh)")
    with pytest.raises(DimensionError):
        codec.Glossary(ents)


def test_claim_ok_and_mismatch():
    assert codec.check_statement("PHOTON(lam=500.0[nm]) = 2.4797[eV]", GL, {})[0] == "ok"
    assert codec.check_statement("PHOTON(lam=500.0[nm]) = 2.5297[eV]", GL, {})[0] == "mismatch"
    assert codec.check_statement("PHOTON(lam=500.0[nm]) = 2.4797[nm]", GL, {})[0] == "dimension"


def test_language_errors():
    for bad in ("FOO(x=1) = 1", "PHOTON(lam=500[nm], z=1) = 2.48[eV]", "PHOTON() = 1[eV]",
                "__import__('os') = 1", "PHOTON(lam=500[nm])"):
        assert codec.check_statement(bad, GL, {})[0] == "language", bad


def test_text_is_never_executed():
    # an attribute access or a lambda is refused by the whitelist, not evaluated
    assert codec.check_statement("(lambda: 1)() = 1", GL, {})[0] == "language"
    assert codec.check_statement("PHOTON.__class__ = 1", GL, {})[0] == "language"


def test_references_and_labels():
    refs = {"t1": {"lam": Q.of(500.0, "nm")}}
    txt = "E: PHOTON(@t1) = 2.4797[eV]\nX: @E = 2.4797[eV]"
    assert codec.check_message(txt, GL, refs) == []


@pytest.mark.parametrize("fam", ["F1", "F6", "F7", "F8"])
@pytest.mark.parametrize("level", [1, 3, 6])
def test_clean_messages_pass_and_match_suite(fam, level):
    t = Fm.make_task(fam, 11, level)
    items = Fm.content(t)
    for f in ("S1", "S2"):
        assert codec.check_message(Fm.render(items, f), GL, Fm.refs_for(t)) == []
    # the glossary formulas agree with the suite's independent implementation
    if fam == "F1":
        e = next(i for i in items if i.get("label") == "E")["out"]
        assert abs(e - t["hidden"]["optimum_kg"]) <= 0.15 + 2e-4 * e
    if fam == "F8":
        u = next(i for i in items if i.get("kind") == "util")["out"]
        # intermediate values are reported to 4 and 3 decimals (A2), so the utility drifts by at most
        # V * steps * 0.5e-4 + steps * 0.5e-3 from the unrounded optimum
        n = len(t["public"]["steps"])
        assert abs(u - t["hidden"]["optimum"]) <= t["public"]["V"] * n * 0.5e-4 + n * 0.5e-3 + 0.005


def test_steno_probes():
    assert steno.shorthand("the emission model") == "the emssn mdl"
    assert steno.morse("sos") == "... --- ..."


def test_negative_claims_keep_rounding_and_labels():
    txt = "n: 1[kgCO2/yr] - 107.6[kgCO2/yr] = -106.6[kgCO2/yr]\nG: @n*2[yr] = -213.2[kgCO2]"
    assert codec.check_message(txt, GL, {}) == []
    assert codec.check_statement("2[cu] - 3.0004[cu] = -1.000[cu]", GL, {})[0] == "ok"


def test_glossary_includes_dependencies():
    assert "PHOTON(" in G.glossary_text(["BRUS"])


def test_bare_numbers_keep_their_decimals():
    assert codec.check_statement("PS(p=0.510, K=3) = 0.8824", GL, {})[0] == "ok"
    assert codec.check_statement("PS(p=0.510, K=3) = 0.9000", GL, {})[0] == "mismatch"
    assert codec.check_statement("PAY(emb=1199.6[kgCO2], net=3589.3[kgCO2/yr]) = 0.34[yr]", GL, {})[0] == "mismatch"


# ---- wave 1: fail-closed checker, limits, names, fusion, strict citation, family ----
HOSTILE = ['X: ' + '+'.join(['1'] * 3000) + ' = 3000', 'X: ' + '+'.join(['1'] * 400) + ' = 400',
           'PHOTON(lam=500.0[nm]) = __q("2.4797","eV")', 'PHOTON(lam=500.0[nm]) = __q(1+1,"eV")',
           'X: 9**9**9 = 1', 'X: ' + '9' * 900 + ' = 1', 'X: (lambda: 1)() = 1', 'X: PHOTON.__class__ = 1',
           'X: [1,2] = 1', 'X: "a" = 1', 'X: sqrt() = 1', 'X: exp(1e308) = 1', 'X: PHOTON(**{}) = 1',
           'X: 1 if 1 else 2 = 1', 'X: -@t1 = 1', '\n' * 600 + 'X: 1 = 1']


@pytest.mark.parametrize("text", HOSTILE)
def test_hostile_input_is_rejected_not_crashing(text):
    out = codec.check_message(text, GL, {"t1": {"lam": Q.of(500.0, "nm")}})
    assert out and all(c in ("language", "mismatch") for _, c, _ in out)


def test_label_may_not_shadow_object_or_repeat():
    refs = {"t1": {"lam": Q.of(500.0, "nm")}}
    assert codec.check_message("t1: PHOTON(@t1) = 2.4797[eV]", GL, refs)[0][1] == "language"
    assert codec.check_message("a: PHOTON(@t1) = 2.4797[eV]\na: PHOTON(@t1) = 2.4797[eV]", GL, refs)[0][1] == "language"


def test_two_objects_giving_one_parameter_are_refused():
    refs = {"S0": {"eff": Q(0.9), "ef": Q.of(0.202, "kgCO2/kWh")}, "S1": {"cop": Q(3.0), "ef": Q.of(0.1, "kgCO2/kWh")}}
    out = codec.check_message("E: HP(@S0, @S1, Q=3000.0[kWh/yr]) = 100.0[kgCO2/yr]", GL, refs)
    assert out[0][1] == "language" and "both" in out[0][2]


def test_strict_refs_closes_p_b1():
    refs = {"S1": {"cop": Q(3.79), "ef": Q.of(0.150, "kgCO2/kWh")}}
    txt = "E: HP(Q=9000.0[kWh/yr], cop=3.79, ef=0.150[kgCO2/kWh]) = 356.2[kgCO2/yr]"
    assert codec.check_message(txt, GL, refs) == []  # S1: arithmetic only
    assert codec.check_message(txt, GL, refs, strict_refs=True)[0][1] == "language"
    assert codec.check_message("E: HP(@S1, Q=9000.0[kWh/yr]) = 356.2[kgCO2/yr]", GL, refs, strict_refs=True) == []


def test_phrase_of_another_family_is_refused():
    assert codec.check_message("!C6", GL, {}, family="F7")[0][1] == "language"
    assert codec.check_message("!C7 !A1", GL, {}, family="F7") == []


@pytest.mark.parametrize("fam", ["F1", "F6", "F7", "F8"])
def test_s2_messages_pass_in_strict_mode_with_family(fam):
    for level in (1, 4):
        t = Fm.make_task(fam, 5, level)
        assert codec.check_message(Fm.render(Fm.content(t), "S2"), GL, Fm.refs_for(t), family=fam, strict_refs=True) == []


# ---- wave 2: admission gate; wave 4: the decision goes to the suite's verifier ----
def test_oracle_admits_clean_entries_and_rejects_a_sign_error():
    from mvl import oracle
    assert all(not v for v in oracle.validate_all(GL).values())
    ents = dict(G.ENTRIES)
    ents["LIFE"] = dict(ents["LIFE"], formula=ents["LIFE"]["formula"].replace("- emb", "+ emb"))
    assert oracle.validate(codec.Glossary(ents), "LIFE")


def test_entry_without_oracle_is_not_admissible():
    from mvl import oracle
    saved = oracle.ORACLE.pop("PAY")
    try:
        assert oracle.validate(GL, "PAY") == ["no independent oracle: not admissible"]
    finally:
        oracle.ORACLE["PAY"] = saved


@pytest.mark.parametrize("fam", ["F1", "F6", "F7", "F8"])
def test_clean_message_with_guard_is_accepted_by_the_suite(fam):
    from mvl import decision
    t = Fm.make_task(fam, 7, 4)
    assert decision.check_decision(t, Fm.render(Fm.content(t, 1), "S2"))[0]


def test_wrong_pick_passes_the_checker_but_not_the_suite():
    from mvl import decision
    t = Fm.make_task("F7", 7, 4)
    txt = Fm.render(Fm.content(t, 1), "S2")
    pick = next(l for l in txt.splitlines() if l.startswith("pick:"))
    other = next(o["id"] for o in t["public"]["options"] if o["id"] != pick[5:].strip())
    bad = txt.replace(pick, "pick: " + other)
    assert codec.check_message(bad, GL, Fm.refs_for(t), family="F7", strict_refs=True) == []
    assert not decision.check_decision(t, bad)[0]
