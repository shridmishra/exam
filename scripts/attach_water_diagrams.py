#!/usr/bin/env python3
"""
Idempotently embeds <div class="sol-diagram-box">...</div> blocks into
matching Water & Wastewater Treatment Technologies PYQ questions,
canonical clusters, and formula playbooks.
"""

import json
import re
from pathlib import Path

WATER_DIR = Path(__file__).resolve().parent.parent / "subjects" / "water"
IMG_DIR = Path(__file__).resolve().parent.parent / "public" / "images" / "water"

DIAGRAM_META = {
    "horizontal_sedimentation_tank.svg": (
        "Plan and Longitudinal Section of Horizontal Rectangular Sedimentation Tank",
        "Figure: Horizontal Rectangular Sedimentation Tank — Plan, Four Zones &amp; Camp–Hazen Settling Trajectory",
    ),
    "circular_water_clarifier.svg": (
        "Plan and Cross-Section of Circular Water Sedimentation Tank",
        "Figure: Circular Sedimentation Tank with Central Feedwell &amp; Mechanical Sludge Scraper",
    ),
    "settling_types_classification.svg": (
        "Four Classes of Settling (Discrete, Flocculent, Zone, Compression)",
        "Figure: Four Fundamental Types of Settling (Fitch / Camp Classification)",
    ),
    "rapid_mixing_devices.svg": (
        "Rapid Mixing Devices (Mechanical Flash Mixer and Hydraulic Jump / Baffled Channel)",
        "Figure: Rapid Mixing Devices — Mechanical Impeller Flash Mixer (Plan &amp; Section) &amp; Hydraulic Mixers",
    ),
    "wtp_flowchart_conventional.svg": (
        "Conventional Water Treatment Plant Process Flowchart (27.5 MLD)",
        "Figure: Conventional Water Treatment Plant Flowchart (27.5 MLD Ujjain WTP Unit Criteria)",
    ),
    "desalination_irrigation_flowcharts.svg": (
        "Process Flow Diagrams for Seawater Desalination and Groundwater Irrigation",
        "Figure: Water Treatment Flow Diagrams — Seawater Desalination (SWRO / MSF) &amp; Irrigation Supply",
    ),
    "clariflocculator_section.svg": (
        "Cross-Section of Circular Clariflocculator (Inner Flocculator and Outer Clarifier)",
        "Figure: Circular Clariflocculator — Inner Flocculation Paddles &amp; Outer Radial Clarifier Zone",
    ),
    "tapered_flocculation.svg": (
        "Three-Stage Tapered Flocculation Basin",
        "Figure: Three-Stage Tapered Flocculation Basin (Stepped Velocity Gradient G₁ &gt; G₂ &gt; G₃)",
    ),
    "jar_test_coagulation.svg": (
        "6-Jar Gang Stirrer Apparatus and Optimum Coagulant Dose Curve",
        "Figure: Laboratory Jar Test Apparatus &amp; Determination of Optimum Alum Dose",
    ),
    "slow_vs_rapid_sand_filter.svg": (
        "Labelled Cross-Sections of Slow Sand Filter and Rapid Sand Filter",
        "Figure: Slow Sand Filter (Schmutzdecke) vs Rapid Sand Gravity Filter (Backwash Troughs &amp; Underdrains)",
    ),
    "multimedia_filter.svg": (
        "Multi-Media Filter Stratification vs Single-Media Sand Filter",
        "Figure: Multi-Media Filter Density Stratification (Anthracite + Silica Sand + Garnet)",
    ),
    "breakpoint_chlorination_curve.svg": (
        "Breakpoint Chlorination Curve Showing Four Stages",
        "Figure: Breakpoint Chlorination Curve (Zones I–IV: Initial Demand, Chloramines, Breakpoint Dip &amp; Free Residual)",
    ),
    "chlorine_ph_speciation.svg": (
        "Dissociation Equilibrium of HOCl vs OCl- with pH",
        "Figure: pH vs Available Chlorine Speciation Curve (HOCl Dominance at pH 6.5–7.5)",
    ),
    "gravity_feed_chlorinator.svg": (
        "Constant-Head Gravity Feed Chlorinator Schematic",
        "Figure: Gravity Feed (Constant-Head Solution) Chlorinator Schematic",
    ),
    "wastewater_bar_screen.svg": (
        "Plan and Longitudinal Section of Hand-Cleaned Bar Screen with Bypass",
        "Figure: Inclined Wastewater Bar Screen — Plan with Overflow Bypass &amp; Longitudinal Section",
    ),
    "grit_chamber_parshall_flume.svg": (
        "Horizontal Grit Chamber with Parshall Flume and Sutro Proportional Weir",
        "Figure: Horizontal-Flow Grit Chamber with Parshall Flume Velocity Control &amp; Sutro Weir",
    ),
    "vortex_aerated_grit_chambers.svg": (
        "Vortex Grit Chamber with Scum Removal and Aerated Grit Chamber",
        "Figure: Mechanized Grit Chambers — Vortex Unit with Scum Skimmer &amp; Aerated Spiral-Roll Chamber",
    ),
    "primary_circular_pst.svg": (
        "Primary Circular Sewage Sedimentation Tank Construction Features",
        "Figure: Primary Circular Sewage Clarifier — Central Feedwell, Scraper, Scum Baffle &amp; V-Notch Weir",
    ),
    "trickling_filter_biofilm.svg": (
        "Trickling Filter Cross-Section and Stratified Biofilm Sloughing Mechanism",
        "Figure: Trickling Filter Cross-Section &amp; Stratified Biofilm Oxidation / Sloughing",
    ),
    "wastewater_treatment_flowsheets.svg": (
        "Wastewater Treatment Process Flow Sheets (ASP, Trickling Filter, SBR)",
        "Figure: Standard Wastewater Treatment Flow Sheets (Conventional ASP, High-Rate TF &amp; SBR)",
    ),
    "asp_microbial_growth_curve.svg": (
        "Batch Microbial Growth Curves in Activated Sludge Process",
        "Figure: Characteristic Microbial Growth Curve in ASP (Lag, Log-Growth, Stationary &amp; Endogenous Phases)",
    ),
    "asp_modifications_flowsheets.svg": (
        "Activated Sludge Process Mixing Regimes and Flow Modifications",
        "Figure: ASP Mixing Regimes &amp; Flow Schemes (Conventional, Step Aeration, Contact Stabilization &amp; CSTR)",
    ),
    "sbr_operating_cycles.svg": (
        "Five Sequential Operating Cycles of Sequencing Batch Reactor (SBR)",
        "Figure: Sequencing Batch Reactor (SBR) Five Sequential Phases (Fill, React, Settle, Draw &amp; Idle)",
    ),
    "aeration_diffused_vs_surface.svg": (
        "Diffused Aeration vs Mechanical Surface Aerator Comparison",
        "Figure: Diffused Aeration System vs Mechanical Surface Aerator",
    ),
    "anaerobic_sludge_digester.svg": (
        "Anaerobic Sludge Digester Stratified Zones and Biogas Recovery",
        "Figure: Anaerobic Sludge Digester — Stratified Zones, Heating &amp; Methane Biogas Dome",
    ),
}

QUESTION_DIAGRAMS = {
    "water_2026_q1_c": "settling_types_classification.svg",
    "water_2026_q1_e": "circular_water_clarifier.svg",
    "water_2026_q2_a": "rapid_mixing_devices.svg",
    "water_2026_q2_e": "slow_vs_rapid_sand_filter.svg",
    "water_2026_q3_d": "breakpoint_chlorination_curve.svg",
    "water_2026_q4_b": "primary_circular_pst.svg",
    "water_2026_q4_c": "grit_chamber_parshall_flume.svg",
    "water_2026_q4_d": "trickling_filter_biofilm.svg",
    "water_2026_q4_e": "primary_circular_pst.svg",
    "water_2026_q5_b": "aeration_diffused_vs_surface.svg",
    "water_2026_q5_c": "asp_microbial_growth_curve.svg",
    "water_2026_q5_e": "asp_modifications_flowsheets.svg",

    "water_2025_q1_c": "horizontal_sedimentation_tank.svg",
    "water_2025_q1_e": "circular_water_clarifier.svg",
    "water_2025_q2_a": "rapid_mixing_devices.svg",
    "water_2025_q2_b": "multimedia_filter.svg",
    "water_2025_q2_c": "tapered_flocculation.svg",
    "water_2025_q2_e": "slow_vs_rapid_sand_filter.svg",
    "water_2025_q3_c": "breakpoint_chlorination_curve.svg",
    "water_2025_q4_a": "trickling_filter_biofilm.svg",
    "water_2025_q4_c": "wastewater_bar_screen.svg",
    "water_2025_q4_d": "primary_circular_pst.svg",
    "water_2025_q4_e": "grit_chamber_parshall_flume.svg",
    "water_2025_q5_b": "asp_modifications_flowsheets.svg",
    "water_2025_q5_c": "aeration_diffused_vs_surface.svg",
    "water_2025_q5_d": "asp_modifications_flowsheets.svg",
    "water_2025_q5_e": "sbr_operating_cycles.svg",

    "water_2024_q1_e": "horizontal_sedimentation_tank.svg",
    "water_2024_q2_b": "slow_vs_rapid_sand_filter.svg",
    "water_2024_q2_d": "jar_test_coagulation.svg",
    "water_2024_q2_e": "slow_vs_rapid_sand_filter.svg",
    "water_2024_q3_d": "breakpoint_chlorination_curve.svg",
    "water_2024_q4_a": "wastewater_bar_screen.svg",
    "water_2024_q4_b": "settling_types_classification.svg",
    "water_2024_q4_c": "trickling_filter_biofilm.svg",
    "water_2024_q4_d": "trickling_filter_biofilm.svg",
    "water_2024_q4_e": "primary_circular_pst.svg",
    "water_2024_q5_b": "sbr_operating_cycles.svg",
    "water_2024_q5_d": "asp_modifications_flowsheets.svg",

    "water_2023_q1_c": "horizontal_sedimentation_tank.svg",
    "water_2023_q1_d": "rapid_mixing_devices.svg",
    "water_2023_q1_e": "horizontal_sedimentation_tank.svg",
    "water_2023_q2_a": "tapered_flocculation.svg",
    "water_2023_q2_c": "multimedia_filter.svg",
    "water_2023_q2_e": "slow_vs_rapid_sand_filter.svg",
    "water_2023_q3_c": "chlorine_ph_speciation.svg",
    "water_2023_q3_d": "breakpoint_chlorination_curve.svg",
    "water_2023_q4_a": "trickling_filter_biofilm.svg",
    "water_2023_q4_c": "grit_chamber_parshall_flume.svg",
    "water_2023_q4_d": "trickling_filter_biofilm.svg",
    "water_2023_q4_e": "primary_circular_pst.svg",
    "water_2023_q5_c": "asp_modifications_flowsheets.svg",
    "water_2023_q5_d": "sbr_operating_cycles.svg",

    "water_2022_q1_a": "horizontal_sedimentation_tank.svg",
    "water_2022_q1_c": "wtp_flowchart_conventional.svg",
    "water_2022_q1_d": "rapid_mixing_devices.svg",
    "water_2022_q2_c": "slow_vs_rapid_sand_filter.svg",
    "water_2022_q2_d": "slow_vs_rapid_sand_filter.svg",
    "water_2022_q2_e": "slow_vs_rapid_sand_filter.svg",
    "water_2022_q3_c": "chlorine_ph_speciation.svg",
    "water_2022_q3_d": "breakpoint_chlorination_curve.svg",
    "water_2022_q4_a": "vortex_aerated_grit_chambers.svg",
    "water_2022_q4_b": "trickling_filter_biofilm.svg",
    "water_2022_q4_c": "wastewater_bar_screen.svg",
    "water_2022_q4_d": "wastewater_treatment_flowsheets.svg",
    "water_2022_q4_e": "grit_chamber_parshall_flume.svg",
    "water_2022_q5_d": "anaerobic_sludge_digester.svg",

    "water_2019_q1_b": "desalination_irrigation_flowcharts.svg",
    "water_2019_q1_d": "rapid_mixing_devices.svg",
    "water_2019_q2_c": "clariflocculator_section.svg",
    "water_2019_q3_b": "chlorine_ph_speciation.svg",
    "water_2019_q3_c": "gravity_feed_chlorinator.svg",
    "water_2019_q3_e": "slow_vs_rapid_sand_filter.svg",
    "water_2019_q4_a": "trickling_filter_biofilm.svg",
    "water_2019_q4_b": "vortex_aerated_grit_chambers.svg",
    "water_2019_q4_c": "primary_circular_pst.svg",
    "water_2019_q4_d": "trickling_filter_biofilm.svg",
    "water_2019_q5_a": "sbr_operating_cycles.svg",
    "water_2019_q5_c": "asp_modifications_flowsheets.svg",
    "water_2019_q5_d": "sbr_operating_cycles.svg",
}

CLUSTER_DIAGRAMS = {
    "water_breakpoint_chlorination": "breakpoint_chlorination_curve.svg",
    "water_plain_sedimentation_design": "circular_water_clarifier.svg",
    "water_primary_circular_pst_design": "primary_circular_pst.svg",
    "water_sbr_process": "sbr_operating_cycles.svg",
    "water_ssf_vs_rsf_design_criteria": "slow_vs_rapid_sand_filter.svg",
    "water_rsf_design_numerical": "slow_vs_rapid_sand_filter.svg",
    "water_trickling_filter_comparison": "trickling_filter_biofilm.svg",
    "water_trickling_filter_principle": "trickling_filter_biofilm.svg",
    "water_wastewater_screening": "wastewater_bar_screen.svg",
    "water_horizontal_sedimentation_assumptions": "horizontal_sedimentation_tank.svg",
    "water_rapid_mixing_coagulating_unit": "rapid_mixing_devices.svg",
    "water_coagulation_fast_mixing": "rapid_mixing_devices.svg",
    "water_multimedia_filtration": "multimedia_filter.svg",
    "water_tapered_flocculation": "tapered_flocculation.svg",
    "water_chlorination_factors": "chlorine_ph_speciation.svg",
    "water_grit_chamber_criteria": "grit_chamber_parshall_flume.svg",
    "water_aerated_vortex_grit": "vortex_aerated_grit_chambers.svg",
    "water_asp_conventional_design": "asp_modifications_flowsheets.svg",
}

PLAYBOOK_DIAGRAMS = {
    "pb_water_breakpoint_chlorination": "breakpoint_chlorination_curve.svg",
    "pb_water_rapid_sand_filter": "slow_vs_rapid_sand_filter.svg",
    "pb_water_asp_design": "asp_modifications_flowsheets.svg",
    "pb_water_trickling_filter": "trickling_filter_biofilm.svg",
    "pb_water_sedimentation_stokes": "circular_water_clarifier.svg",
}


def make_diagram_box(svg_file: str) -> str:
    if not (IMG_DIR / svg_file).exists():
        raise FileNotFoundError(f"Missing SVG diagram: {IMG_DIR / svg_file}")
    alt, caption = DIAGRAM_META[svg_file]
    return (
        f'<div class="sol-diagram-box">'
        f'<img src="/images/water/{svg_file}" alt="{alt}" class="sol-diagram-img" loading="lazy" />'
        f'<span class="sol-diagram-caption">{caption}</span>'
        f'</div>'
    )


def upsert_diagram(html: str, svg_file: str | None) -> str:
    cleaned = re.sub(r'<div class="sol-diagram-box">[\s\S]*?</div>\s*', '', html).lstrip()
    if not svg_file:
        return cleaned
    return make_diagram_box(svg_file) + cleaned


def main() -> None:
    updated_qs = 0
    for fn in [
        "questions_2026.json",
        "questions_2025.json",
        "questions_2024.json",
        "questions_2023.json",
        "questions_2022.json",
        "questions_2019.json",
    ]:
        fpath = WATER_DIR / fn
        data = json.loads(fpath.read_text(encoding="utf-8"))
        for q in data:
            svg = QUESTION_DIAGRAMS.get(q["id"])
            new_sol = upsert_diagram(q["solution"], svg)
            if new_sol != q["solution"]:
                q["solution"] = new_sol
                updated_qs += 1
        fpath.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    canon_path = WATER_DIR / "canonical_data.json"
    canon = json.loads(canon_path.read_text(encoding="utf-8"))
    for c in canon:
        svg = CLUSTER_DIAGRAMS.get(c["id"])
        c["master_solution"] = upsert_diagram(c["master_solution"], svg)
    canon_path.write_text(json.dumps(canon, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    pb_path = WATER_DIR / "formula_playbooks.json"
    pbs = json.loads(pb_path.read_text(encoding="utf-8"))
    for pb in pbs:
        svg = PLAYBOOK_DIAGRAMS.get(pb["id"])
        pb["solution"] = upsert_diagram(pb["solution"], svg)
    pb_path.write_text(json.dumps(pbs, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"✓ Updated {updated_qs} questions, {len(CLUSTER_DIAGRAMS)} clusters, and {len(PLAYBOOK_DIAGRAMS)} playbooks with vector diagrams.")


if __name__ == "__main__":
    main()
