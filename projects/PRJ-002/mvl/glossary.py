"""The glossary of the language: constants, formula entries, phrase briefs and word briefs.

A formula entry is a stenographic 'brief': one name stands for a whole formula with typed
parameters. Each entry also carries the words a prose message would use for the same content,
so that the same facts can be rendered in every format and compared token for token.

Families of PRJ-001 covered: F1 (building physics, emissions), F6 (quantum physics, materials
chemistry), F7 (life-cycle economics), F8 (reliability, agent design). ARRH (chemistry) and
LOGIST (biology) are entries no task uses: they exist to test that admission rejects them.
"""

CONSTANTS = {
    # name: (value, unit, words)
    "hb2m": (0.0380998, "eV*nm^2", "hbar squared over twice the electron mass"),
    "ke": (1.439965, "eV*nm", "the Coulomb constant e squared over four pi epsilon zero"),
    "hc": (1239.84198, "eV*nm", "Planck's constant times the speed of light"),
    "kB": (1.380649e-23, "J/K", "Boltzmann's constant"),
}

UNIT_WORDS = {
    "nm": "nanometres", "eV": "electronvolts", "W/K": "watts per kelvin",
    "K*day/yr": "kelvin-days per year", "kWh/yr": "kilowatt-hours per year",
    "kgCO2/kWh": "kilograms of CO2 per kilowatt-hour", "kgCO2/yr": "kilograms of CO2 per year",
    "kgCO2": "kilograms of CO2", "W": "watts", "yr": "years", "EUR": "euros", "cu": "cost units",
    "1": "", "1/s": "per second", "J": "joules", "K": "kelvin", "1/yr": "per year",
}
UNIT_MATH = {
    "nm": "nm", "eV": "eV", "W/K": "W/K", "K*day/yr": "K·d/yr", "kWh/yr": "kWh/yr",
    "kgCO2/kWh": "kg CO₂/kWh", "kgCO2/yr": "kg CO₂/yr", "kgCO2": "kg CO₂", "W": "W", "yr": "yr",
    "EUR": "€", "cu": "cu", "1": "", "1/s": "1/s", "J": "J", "K": "K", "1/yr": "1/yr",
}

# Each entry: params [(name, unit, prose phrase, math symbol)], output unit, formula in the
# expression grammar, a one-line description, the prose of the method, the math of the method,
# the prose verb and noun of the output, the math symbol of the output.
ENTRIES = {
    "PHOTON": dict(
        params=[("lam", "nm", "a wavelength of", "λ")], out="eV",
        formula="hc/lam", desc="photon energy at wavelength lam",
        prose="The photon energy at a wavelength is Planck's constant times the speed of light, "
              "1239.84198 electronvolt-nanometres, divided by the wavelength.",
        math="E = hc/λ, hc = 1239.84198 eV·nm.", noun="the photon energy", sym="hc/λ"),
    "BRUS": dict(
        params=[("R", "nm", "a radius of", "R"), ("Eg", "eV", "a band gap of", "E_g"),
                ("me", "1", "an electron effective mass of", "mₑ"),
                ("mh", "1", "a hole effective mass of", "mₕ"),
                ("eps", "1", "a relative permittivity of", "ε")], out="eV",
        formula="Eg + hb2m*pi**2/R**2*(1/me + 1/mh) - 1.786*ke/(eps*R)",
        desc="Brus model: emission energy of a quantum dot of radius R",
        prose="By the Brus model, the emission energy of a quantum dot of radius R is the bulk band gap, "
              "plus hbar squared pi squared over twice the electron mass times R squared, multiplied by the "
              "sum of the inverse electron and hole effective masses, minus 1.786 times e squared over four "
              "pi epsilon zero times the relative permittivity times R; hbar squared over twice the electron "
              "mass is 0.0380998 electronvolt square nanometres and e squared over four pi epsilon zero is "
              "1.439965 electronvolt-nanometres.",
        math="E(R) = E_g + ħ²π²/(2m₀R²)·(1/mₑ + 1/mₕ) − 1.786e²/(4πε₀εR), ħ²/2m₀ = 0.0380998 eV·nm², "
             "e²/4πε₀ = 1.439965 eV·nm.", noun="an emission energy", sym="E(R)"),
    "HEAT": dict(
        params=[("H0", "W/K", "a heat loss coefficient of", "H₀"),
                ("dHs", "W/K", "a total reduction by insulation of", "ΣΔH"),
                ("HDD", "K*day/yr", "heating degree-days of", "HDD")], out="kWh/yr",
        formula="(H0 - dHs)*HDD*24[h/day]", desc="annual useful heat demand",
        prose="The annual useful heat demand is the heat loss coefficient, reduced by the insulation chosen, "
              "times the heating degree-days times 24 hours per day.",
        math="Q = (H₀ − ΣΔH)·HDD·24 h/d.", noun="an annual useful heat demand", sym="Q"),
    "BOILER": dict(
        params=[("Q", "kWh/yr", "a heat demand of", "Q"), ("eff", "1", "an efficiency of", "η"),
                ("ef", "kgCO2/kWh", "a fuel emission factor of", "ef")], out="kgCO2/yr",
        formula="Q/eff*ef", desc="annual emissions of a boiler",
        prose="The annual emissions of a boiler are the heat demand divided by the boiler efficiency, times "
              "the emission factor of the fuel.",
        math="E_boiler = Q/η·ef.", noun="annual emissions", sym="E"),
    "HP": dict(
        params=[("Q", "kWh/yr", "a heat demand of", "Q"),
                ("cop", "1", "a coefficient of performance of", "COP"),
                ("ef", "kgCO2/kWh", "an electricity emission factor of", "ef")], out="kgCO2/yr",
        formula="Q/cop*ef", desc="annual emissions of a heat pump",
        prose="The annual emissions of a heat pump are the heat demand divided by its coefficient of "
              "performance, times the emission factor of electricity.",
        math="E_HP = Q/COP·ef.", noun="annual emissions", sym="E"),
    "EMB": dict(
        params=[("N", "1", "a number of nodes of", "N"),
                ("emb_node", "kgCO2", "embodied emissions per node of", "e_node"),
                ("emb_gw", "kgCO2", "gateway embodied emissions of", "e_gw")], out="kgCO2",
        formula="N*emb_node + emb_gw", desc="embodied emissions of a deployment",
        prose="The embodied emissions of a deployment are the number of nodes times the embodied emissions "
              "of one node, plus those of the gateway.",
        math="e = N·e_node + e_gw.", noun="embodied emissions", sym="e"),
    "NET": dict(
        params=[("s", "1", "a saved fraction of", "s"), ("Q", "kWh/yr", "a building energy use of", "Q"),
                ("ef_q", "kgCO2/kWh", "a building emission factor of", "ef_q"),
                ("N", "1", "a number of nodes of", "N"), ("p_node", "W", "a power per node of", "p_node"),
                ("p_gw", "W", "a gateway power of", "p_gw"),
                ("ef_el", "kgCO2/kWh", "an electricity emission factor of", "ef_el")], out="kgCO2/yr",
        formula="s*Q*ef_q - (N*p_node + p_gw)*8760[h/yr]*ef_el", desc="annual net saving of a deployment",
        prose="The annual net saving of a deployment is the saved fraction times the building's annual "
              "energy use times its emission factor, minus the continuous power of all nodes and the gateway "
              "times 8760 hours per year times the emission factor of electricity.",
        math="n = s·Q·ef_q − (N·p_node + p_gw)·8760 h/yr·ef_el.", noun="an annual net saving", sym="n"),
    "PAY": dict(
        params=[("emb", "kgCO2", "embodied emissions of", "e"),
                ("net", "kgCO2/yr", "an annual net saving of", "n")], out="yr",
        formula="emb/net", desc="carbon payback time",
        prose="The carbon payback time is the embodied emissions divided by the annual net saving.",
        math="T = e/n.", noun="a payback time", sym="T"),
    "LIFE": dict(
        params=[("net", "kgCO2/yr", "an annual net saving of", "n"), ("L", "yr", "a lifetime of", "L"),
                ("emb", "kgCO2", "embodied emissions of", "e")], out="kgCO2",
        formula="net*L - emb", desc="lifetime net saving",
        prose="The lifetime net saving is the annual net saving times the lifetime, minus the embodied "
              "emissions.",
        math="G = n·L − e.", noun="a lifetime net saving", sym="G"),
    "PS": dict(
        params=[("p", "1", "a success probability per attempt of", "p"),
                ("K", "1", "a maximum number of attempts of", "K")], out="1",
        formula="1 - (1 - p)**K", desc="success probability with at most K checked attempts",
        prose="With a perfect check after each attempt and at most K attempts, a step succeeds with "
              "probability one minus the probability of failure raised to the power K.",
        math="P = 1 − (1 − p)^K.", noun="a success probability", sym="P"),
    "CR": dict(
        params=[("p", "1", "a success probability per attempt of", "p"),
                ("c", "cu", "a cost per attempt of", "c"), ("v", "cu", "a cost per check of", "v"),
                ("K", "1", "a maximum number of attempts of", "K")], out="cu",
        formula="(c + v)*(1 - (1 - p)**K)/p", desc="expected cost with at most K checked attempts",
        prose="Its expected cost is the cost of an attempt plus a check, times the expected number of "
              "attempts, which is one minus the probability of failure raised to the power K, divided by "
              "the success probability.",
        math="C = (c + v)·(1 − (1 − p)^K)/p.", noun="an expected cost", sym="C"),
    # Never used by any task of the suite: admission must reject them.
    "ARRH": dict(
        params=[("A", "1/s", "a pre-exponential factor of", "A"), ("Ea", "J", "an activation energy of", "E_a"),
                ("T", "K", "a temperature of", "T")], out="1/s",
        formula="A*exp(-Ea/(kB*T))", desc="Arrhenius rate constant",
        prose="By the Arrhenius law, the rate constant is the pre-exponential factor times the exponential "
              "of minus the activation energy over Boltzmann's constant times the temperature.",
        math="k = A·exp(−E_a/(k_B T)).", noun="a rate constant", sym="k"),
    "LOGIST": dict(
        params=[("r", "1/yr", "a growth rate of", "r"), ("Kc", "1", "a carrying capacity of", "K"),
                ("N0", "1", "an initial population of", "N₀"), ("t", "yr", "a time of", "t")], out="1",
        formula="Kc/(1 + (Kc/N0 - 1)*exp(-r*t))", desc="logistic population growth",
        prose="By the logistic law, the population is the carrying capacity divided by one plus the carrying "
              "capacity over the initial population minus one, times the exponential of minus the growth "
              "rate times the time.",
        math="N(t) = K/(1 + (K/N₀ − 1)·e^(−rt)).", noun="a population", sym="N"),
}

# Phrase briefs: recurring sentences of the qualitative part of a record.
PHRASES = {
    "A1": "All constants and input data are taken exactly as given in the task statement.",
    "A2": "Values are rounded only when reported, and every later step uses the reported values.",
    "Z1": "The claim is wrong if recomputing any stated formula from the task data gives a value outside "
          "the rounding of the reported value.",
    "C6": "Each radius lies in the interval from 1 to 10 nanometres and reproduces the emission energy of "
          "its target.",
    "C1": "No other combination of options and system within the budget has lower annual emissions.",
    "C7": "The chosen option has the largest lifetime net saving among the options whose payback is "
          "within the limit.",
    "C8": "No other configuration of the steps has a higher utility.",
}

# Word briefs: abbreviations of single common words, Morse-style. Expected to be rejected.
WORDS = {"the": "~t", "of": "~o", "and": "~a", "kilograms": "~k", "per": "~p", "with": "~w",
         "emissions": "~e", "year": "~y"}

PREAMBLE = (
    "Message language: one statement per line. `label: expr = value` claims a value; `a == b` claims "
    "equality; `a <= b` claims an order. A number with a unit is written 12.5[kWh/yr]; a number without "
    "brackets is dimensionless. NAME(arg=value, ...) applies a glossary formula. `!X` and `?X` stand for "
    "the glossary sentence X. `pick:` names the chosen solution.")
REF_PREAMBLE = (
    "@name stands for all fields of the object `name` of the task data (a material, an option, a "
    "system, a step, a target, or `task` for the top-level values); @name.field for one field.")


def entry_definition(name):
    e = ENTRIES[name]
    ps = ",".join(p if u == "1" else "%s[%s]" % (p, u) for p, u, _, _ in e["params"])
    return "%s(%s)[%s] = %s | %s" % (name, ps, e["out"], e["formula"], e["desc"])


def constant_definition(name):
    v, u, _ = CONSTANTS[name]
    return "%s = %s[%s]" % (name, repr(v), u)


def phrase_definition(code):
    return "!%s = %s" % (code, PHRASES[code])


def word_definition(word):
    return "%s = %s" % (WORDS[word], word)


# A brief whose lines also write another entry needs that entry in the glossary.
DEPENDS = {"BRUS": ["PHOTON"]}
ENTRY_CONSTANTS = {"PHOTON": ["hc"], "BRUS": ["hb2m", "ke"], "ARRH": ["kB"]}


def glossary_text(entries=(), phrases=(), words=(), refs=False, syntax=False):
    """The text a reader must hold to decode messages that use these briefs."""
    lines = []
    if entries or phrases or refs or syntax:
        lines.append(PREAMBLE)
    if refs:
        lines.append(REF_PREAMBLE)
    entries = sorted(set(entries) | {d for e in entries for d in DEPENDS.get(e, [])})
    consts = sorted({c for e in entries for c in ENTRY_CONSTANTS.get(e, [])})
    lines += [constant_definition(c) for c in consts]
    lines += [entry_definition(e) for e in sorted(entries)]
    lines += [phrase_definition(p) for p in sorted(phrases)]
    lines += [word_definition(w) for w in sorted(words)]
    return "\n".join(lines)
