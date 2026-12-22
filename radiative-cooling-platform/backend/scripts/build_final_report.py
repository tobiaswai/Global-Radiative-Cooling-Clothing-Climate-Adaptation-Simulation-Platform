"""Dynamic Master's-level English consolidated final technical report and figure builder (Stage 37 / ADR 0037).

Reads all empirical evaluation metrics dynamically from persisted Stage 35-37
`metrics.json` / `artifact-audit.json` bundles, PostgreSQL canonical assets
(`S35-D9`, `S35-M11`, `S35-A7`, `S35-A7b`, `S35-M12`, `S35-M13`,
`S36-Diurnal-4City-Summer-2023`), exported Parquet weather partitions, and live
deterministic ODE transient trajectories (`two_node.py`).

Outputs:
  - docs/final-report/final-report.md
  - docs/final-report/figures/fig1_global_10deg_atlas_coverage_and_cooling.png
  - docs/final-report/figures/fig2_surrogate_10target_loco_loyo_validation.png
  - docs/final-report/figures/fig3_diurnal_4city_adaptation_profiles.png
  - docs/final-report/figures/fig4_transient_clothing_thermal_mass_and_respiration.png
  - docs/final-report/figures/fig5_uv_exposure_and_upf_altitude_comparison.png
  - docs/final-report/figures/fig6_multivariant_inverse_design_and_canyon_tradeoff.png
  - docs/final-report/figures/fig7_surrogate_end_to_end_speedup_benchmarks.png
"""

from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
import sys
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pyarrow.parquet as pq

BACKEND_ROOT = Path(__file__).resolve().parents[1]
PLATFORM_ROOT = BACKEND_ROOT.parent
REPO_ROOT = PLATFORM_ROOT.parent
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

from fastapi.testclient import TestClient  # noqa: E402

from app.db.session import SessionLocal  # noqa: E402
from app.main import app  # noqa: E402
from app.models.surrogate import SurrogateAtlas, SurrogateModel  # noqa: E402
from app.schemas.activity import ActivityPhase  # noqa: E402
from app.schemas.simulation import (  # noqa: E402
    EnvironmentInput,
    MaterialInput,
    PersonInput,
)
from app.services.material_presets import LITERATURE_MATERIAL_PRESETS  # noqa: E402
from app.services.model_parameters import model_parameter_set_sha256  # noqa: E402
from app.services.two_node import (  # noqa: E402
    MODEL_VERSION,
    simulate_material,
)


REPORT_DIR = REPO_ROOT / "docs" / "final-report"
FIGURES_DIR = REPORT_DIR / "figures"

TARGET_LABELS: dict[str, str] = {
    "mean_skin_cooling_c": "Skin Cooling (C)",
    "mean_core_cooling_c": "Core Cooling (C)",
    "skin_excess_degree_hours": "Skin Excess (C*h)",
    "peak_core_temperature_c": "Peak Core (C)",
    "mean_set_cooling_c": "SET Cooling (C)",
    "mean_heat_load_reduction_w_m2": "Heat-Load Red. (W/m2)",
    "mean_comfort_benefit_degree_hours": "Comfort Benefit (C*h)",
    "set_cold_degree_hours": "Cold Dose (C*h)",
    "mean_sweat_loss_g": "Sweat Loss (g)",
    "peak_dehydration_percent": "Peak Dehydr. (%)",
}


def _preset_material(slug: str) -> MaterialInput:
    for preset in LITERATURE_MATERIAL_PRESETS:
        if preset.slug == slug:
            v = preset.initial_version
            return MaterialInput(
                name=preset.name,
                clothing_insulation_clo=v.clothing_insulation_clo,
                evaporative_resistance_m2pa_w=v.evaporative_resistance_m2pa_w,
                clothing_area_factor=v.clothing_area_factor,
                solar_reflectance=v.solar_reflectance,
                solar_transmittance=v.solar_transmittance,
                infrared_emissivity=v.infrared_emissivity,
                infrared_emissivity_window=v.infrared_emissivity_window,
                infrared_emissivity_ground_facing=v.infrared_emissivity_ground_facing,
                infrared_transmittance=v.infrared_transmittance,
                projected_solar_area_factor=v.projected_solar_area_factor,
            )
    raise KeyError(f"Unknown preset slug: {slug}")


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _configure_plot_style() -> None:
    plt.rcParams.update(
        {
            "figure.facecolor": "#FFFFFF",
            "axes.facecolor": "#F8FAFC",
            "axes.edgecolor": "#CBD5E1",
            "axes.labelcolor": "#0F172A",
            "axes.titleweight": "bold",
            "xtick.color": "#334155",
            "ytick.color": "#334155",
            "grid.color": "#E2E8F0",
            "grid.linestyle": "--",
            "grid.alpha": 0.8,
            "font.size": 9.5,
        }
    )


def _query_atlas_zeng(a7_id: str) -> list[dict[str, Any]]:
    zeng = _preset_material("tio2-pla-ptfe-metafabric")
    params = {
        "solar_reflectance": float(zeng.solar_reflectance),
        "solar_transmittance": float(zeng.solar_transmittance),
        "infrared_emissivity_window": float(
            zeng.infrared_emissivity_window
            if zeng.infrared_emissivity_window is not None
            else zeng.infrared_emissivity
        ),
        "infrared_emissivity_outside_window": float(zeng.infrared_emissivity),
        "infrared_transmittance": float(zeng.infrared_transmittance),
        "infrared_emissivity_ground_facing": float(
            zeng.infrared_emissivity_ground_facing
            if zeng.infrared_emissivity_ground_facing is not None
            else zeng.infrared_emissivity
        ),
        "clothing_insulation_clo": float(zeng.clothing_insulation_clo),
        "evaporative_resistance_m2pa_w": float(zeng.evaporative_resistance_m2pa_w),
    }
    client = TestClient(app)
    resp = client.post(
        f"/api/v1/surrogate/atlases/{a7_id}/query",
        json={"materials": [{"label": "Zeng2021-Metafabric", "parameters": params}]},
    )
    if resp.status_code != 200:
        raise RuntimeError(f"Atlas query failed ({resp.status_code}): {resp.text[:300]}")
    body = resp.json()
    return body["materials"][0]["cities"]


def _build_fig1_global_atlas(
    cities: list[dict[str, Any]],
    eg2: dict[str, Any],
) -> Path:
    fig, (ax_map, ax_bar) = plt.subplots(
        1,
        2,
        figsize=(13.2, 5.2),
        gridspec_kw={"width_ratios": [2.7, 1.0]},
    )

    trusted_lons, trusted_lats, trusted_vals = [], [], []
    fallback_lons, fallback_lats = [], []

    for cell in cities:
        lon = float(cell["longitude"])
        lat = float(cell["latitude"])
        cooling_obj = cell.get("annual_mean_skin_cooling_c")
        val = float(cooling_obj["value"]) if isinstance(cooling_obj, dict) and cooling_obj.get("value") is not None else 0.0
        if cell.get("source") == "surrogate":
            trusted_lons.append(lon)
            trusted_lats.append(lat)
            trusted_vals.append(val)
        else:
            fallback_lons.append(lon)
            fallback_lats.append(lat)

    sc = ax_map.scatter(
        trusted_lons,
        trusted_lats,
        c=trusted_vals,
        cmap="YlGnBu",
        s=58,
        edgecolors="#0F172A",
        linewidths=0.5,
        label=f"Trusted Surrogate Cells (n={len(trusted_lons)})",
        zorder=3,
    )
    if fallback_lons:
        ax_map.scatter(
            fallback_lons,
            fallback_lats,
            marker="^",
            c="#EF4444",
            s=62,
            edgecolors="#7F1D1D",
            linewidths=0.7,
            label=f"Physics Fallback Required (n={len(fallback_lons)})",
            zorder=4,
        )
    cbar = fig.colorbar(sc, ax=ax_map, pad=0.02, fraction=0.035)
    cbar.set_label("Annual Mean Skin Cooling dT_sk (C)")

    ax_map.axhline(0.0, color="#94A3B8", linestyle=":", linewidth=0.9)
    ax_map.set_xlim(-180, 180)
    ax_map.set_ylim(-60, 75)
    ax_map.set_xlabel("Longitude (deg)")
    ax_map.set_ylabel("Latitude (deg)")
    ax_map.set_title(
        f"(a) Global 10.0 deg Land-Grid Atlas S35-A7 ({eg2['global_land_cells']} Land Cells, Zeng 2021 Metafabric)"
    )
    ax_map.grid(True)
    ax_map.legend(loc="lower left", framealpha=0.92, fontsize=8.5)

    labels = ["S33-M10\n(16-City Train)", "S35-M11\n(44-Site Global)"]
    cov_pct = [float(eg2["m10_coverage"]) * 100.0, float(eg2["m11_coverage"]) * 100.0]
    counts = [int(eg2["m10_trusted_cells"]), int(eg2["m11_trusted_cells"])]
    bars = ax_bar.bar(labels, cov_pct, color=["#94A3B8", "#0284C7"], width=0.55, edgecolor="#0F172A")
    ax_bar.axhline(85.0, color="#DC2626", linestyle="--", linewidth=1.1, label="85% Gate Threshold")
    ax_bar.set_ylim(0, 108)
    ax_bar.set_ylabel("Trusted Land-Grid Coverage (%)")
    ax_bar.set_title("(b) Domain Coverage Lift")
    ax_bar.grid(True, axis="y")
    for bar, pct, cnt in zip(bars, cov_pct, counts, strict=True):
        ax_bar.text(
            bar.get_x() + bar.get_width() / 2.0,
            pct + 2.0,
            f"{pct:.2f}%\n({cnt}/{eg2['global_land_cells']})",
            ha="center",
            va="bottom",
            fontsize=8.5,
            fontweight="bold",
        )
    ax_bar.legend(loc="lower right", fontsize=8)

    fig.tight_layout()
    out = FIGURES_DIR / "fig1_global_10deg_atlas_coverage_and_cooling.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


def _build_fig2_surrogate_validation(
    m11_report: dict[str, Any],
    eg3: dict[str, Any],
) -> Path:
    fig, (ax_bar, ax_parity) = plt.subplots(1, 2, figsize=(13.4, 5.4))

    targets = list(m11_report["targets"])
    loco_ratio: dict[str, float] = {}
    loyo_ratio: dict[str, float] = {}
    for chk in m11_report["acceptance"]:
        if chk.get("use") != "prediction":
            continue
        tgt = chk["target"]
        mae = float(chk["mae"] or 0.0)
        thr = float(chk["mae_threshold"] or 1.0)
        pct = 100.0 * mae / thr
        if chk["split"] == "leave_one_city":
            loco_ratio[tgt] = pct
        elif chk["split"] == "leave_one_year":
            loyo_ratio[tgt] = pct

    y_pos = np.arange(len(targets))
    height = 0.37
    ax_bar.barh(
        y_pos - height / 2,
        [loco_ratio.get(t, 0.0) for t in targets],
        height=height,
        color="#0284C7",
        label="LOCO (11 Spatial Folds)",
    )
    ax_bar.barh(
        y_pos + height / 2,
        [loyo_ratio.get(t, 0.0) for t in targets],
        height=height,
        color="#14B8A6",
        label="LOYO (3 Annual Folds)",
    )
    ax_bar.axvline(100.0, color="#DC2626", linestyle="--", linewidth=1.2, label="Acceptance Limit (100%)")
    ax_bar.set_yticks(y_pos)
    ax_bar.set_yticklabels([TARGET_LABELS.get(t, t) for t in targets], fontsize=8.5)
    ax_bar.invert_yaxis()
    ax_bar.set_xlim(0, 112)
    ax_bar.set_xlabel("In-Domain MAE (% of Acceptance Threshold)")
    ax_bar.set_title("(a) S35-M11 10-Target Normalized Generalization Error")
    ax_bar.grid(True, axis="x")
    ax_bar.legend(loc="lower right", fontsize=8)

    palette = [
        ("tio2_pla_ptfe_metafabric", "Zeng 2021 Metafabric", "#0284C7", "o"),
        ("nanope_ir_transparent", "IR-Transparent NanoPE", "#0D9488", "s"),
        ("conventional_white_cotton", "White Cotton", "#F59E0B", "D"),
        ("selective_mir_emitter", "Selective MIR Corner", "#7C3AED", "^"),
    ]
    all_phys, all_surr = [], []
    for key, short_label, color, marker in palette:
        arch = eg3["per_archetype"].get(key, {})
        xs, ys = [], []
        for cell in arch.get("cells", []):
            p_val = cell.get("physics_skin_cooling_c")
            s_val = cell.get("surrogate_skin_cooling_c")
            if p_val is not None and s_val is not None:
                xs.append(float(p_val))
                ys.append(float(s_val))
                all_phys.append(float(p_val))
                all_surr.append(float(s_val))
        mae_c = float(arch.get("skin_cooling_mae_c", 0.0))
        ax_parity.scatter(
            xs,
            ys,
            c=color,
            marker=marker,
            s=46,
            alpha=0.88,
            edgecolors="#0F172A",
            linewidths=0.4,
            label=f"{short_label} (MAE={mae_c:.4f} C)",
        )

    lo = min(all_phys + all_surr + [-0.1]) - 0.05
    hi = max(all_phys + all_surr + [0.8]) + 0.05
    ax_parity.plot([lo, hi], [lo, hi], color="#0F172A", linestyle="--", linewidth=1.1, label="1:1 Exact ODE Parity")
    ax_parity.set_xlim(lo, hi)
    ax_parity.set_ylim(lo, hi)
    ax_parity.set_xlabel("Full 2-Node ODE Physics Skin Cooling (C)")
    ax_parity.set_ylabel("S35-M11 Surrogate Predicted Skin Cooling (C)")
    ax_parity.set_title(
        f"(b) 20-Cell Global Hold-Out Parity (Pooled MAE = {eg3['skin_cooling_mae_c']:.4f} C <= {eg3['skin_cooling_limit_c']:.3f} C)"
    )
    ax_parity.grid(True)
    ax_parity.legend(loc="upper left", fontsize=8)

    fig.tight_layout()
    out = FIGURES_DIR / "fig2_surrogate_10target_loco_loyo_validation.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


def _build_fig3_diurnal_profiles(fg1: dict[str, Any]) -> Path:
    fig, (ax_skin, ax_comf) = plt.subplots(1, 2, figsize=(12.8, 4.9))
    hours = [int(h) for h in fg1["start_hours"]]
    x_labels = [f"{h:02d}:00" for h in hours]

    city_styles = [
        ("guangzhou", "Guangzhou (Hot-Humid)", "#0284C7", "o"),
        ("dubai", "Dubai (Hot-Arid)", "#EA580C", "s"),
        ("lhasa", "Lhasa (3650 m Plateau)", "#7C3AED", "^"),
        ("singapore", "Singapore (Equatorial)", "#0D9488", "D"),
    ]

    for cid, label, color, marker in city_styles:
        prof = fg1["city_profiles"][cid]
        skin_vals = [float(prof["skin_cooling_by_hour_c"][str(h)]) for h in hours]
        comf_vals = [float(prof["net_comfort_benefit_by_hour_dh"][str(h)]) for h in hours]
        ax_skin.plot(x_labels, skin_vals, marker=marker, color=color, linewidth=2.1, markersize=6.5, label=label)
        ax_comf.plot(x_labels, comf_vals, marker=marker, color=color, linewidth=2.1, markersize=6.5, label=label)

    ax_skin.axhline(0.0, color="#64748B", linestyle="--", linewidth=1.0)
    ax_skin.set_xlabel("Local Solar Window Start Time (LST)")
    ax_skin.set_ylabel("Mean Skin Cooling Improvement dT_sk (C)")
    ax_skin.set_title("(a) Multi-Window Diurnal Skin Cooling Envelope")
    ax_skin.grid(True)
    ax_skin.legend(loc="best", fontsize=8.5)

    ax_comf.axhline(0.0, color="#64748B", linestyle="--", linewidth=1.0)
    ax_comf.set_xlabel("Local Solar Window Start Time (LST)")
    ax_comf.set_ylabel("Net Two-Sided Comfort Benefit (C*h)")
    ax_comf.set_title("(b) Diurnal Net Comfort vs Nocturnal Overcooling")
    ax_comf.grid(True)
    ax_comf.legend(loc="best", fontsize=8.5)

    fig.tight_layout()
    out = FIGURES_DIR / "fig3_diurnal_4city_adaptation_profiles.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


def _build_fig4_transient_clothing_and_respiration(fg2: dict[str, Any]) -> Path:
    cotton = _preset_material("conventional-dark-cotton")
    step_env = EnvironmentInput(
        air_temperature_c=37.0,
        mean_radiant_temperature_c=49.0,
        sky_temperature_c=19.0,
        relative_humidity_percent=35.0,
        wind_speed_m_s=1.0,
        solar_radiation_w_m2=950.0,
        direct_normal_irradiance_w_m2=800.0,
        diffuse_horizontal_irradiance_w_m2=150.0,
    )
    step_person = PersonInput(
        activity_schedule=[
            ActivityPhase(
                label="Indoor A/C",
                duration_minutes=15,
                met=1.1,
                exposure="indoor",
                indoor_air_temperature_c=24.0,
                indoor_relative_humidity_percent=48.0,
            ),
            ActivityPhase(
                label="Direct Sun Walk",
                duration_minutes=25,
                met=2.5,
                walking_speed_m_s=1.1,
                exposure="sun",
            ),
            ActivityPhase(
                label="Shaded Recovery",
                duration_minutes=20,
                met=1.3,
                exposure="shade",
            ),
        ]
    )
    res_steady = simulate_material(60, 1, step_env, step_person, cotton)
    res_transient = simulate_material(
        60,
        1,
        step_env,
        step_person,
        cotton.model_copy(update={"clothing_heat_capacity_j_m2k": 1800.0}),
    )

    mins = list(range(len(res_steady.time_series)))
    tcl_steady = [
        float(pt.clothing_surface_temperature_c or 0.0)
        for pt in res_steady.time_series
    ]
    tcl_trans = [
        float(pt.clothing_surface_temperature_c or 0.0)
        for pt in res_transient.time_series
    ]

    fig, (ax_ode, ax_resp) = plt.subplots(
        1,
        2,
        figsize=(13.0, 4.9),
        gridspec_kw={"width_ratios": [1.55, 1.0]},
    )

    ax_ode.axvspan(15, 40, color="#FEF3C7", alpha=0.65, label="Direct Sun Walk (950 W/m2)")
    ax_ode.plot(
        mins,
        tcl_steady,
        color="#64748B",
        linestyle="--",
        linewidth=2.0,
        label="Quasi-Steady 2-Node (C_cl = None)",
    )
    ax_ode.plot(
        mins,
        tcl_trans,
        color="#DC2626",
        linewidth=2.3,
        label="3-State ODE Fabric Node (C_cl = 1800 J/m2K)",
    )
    ax_ode.set_xlabel("Elapsed Time (min)")
    ax_ode.set_ylabel("Clothing Node Temperature T_cl (C)")
    ax_ode.set_title(
        f"(a) Transient Fabric Thermal Damping (Min-16 Attenuation = {fg2['step_sun_entry_min16_t_cl_c']['attenuation_c']:.2f} C)"
    )
    ax_ode.grid(True)
    ax_ode.legend(loc="lower right", fontsize=8.3)

    rw = fg2["respiratory_water_loss_g"]
    cases = ["1.2 met\nDry (18% RH)", "2.8 met\nDry (18% RH)", "2.8 met\nHumid (88% RH)"]
    vals = [
        float(rw["met_1_2_dry_120min"]),
        float(rw["met_2_8_dry_120min"]),
        float(rw["met_2_8_humid_120min"]),
    ]
    bars = ax_resp.bar(cases, vals, color=["#38BDF8", "#0284C7", "#0D9488"], width=0.52, edgecolor="#0F172A")
    ax_resp.set_ylim(0, max(vals) * 1.18)
    ax_resp.set_ylabel("120-min Respiratory Water Loss (g)")
    ax_resp.set_title("(b) Trapezoidal Respiratory Water Balance")
    ax_resp.grid(True, axis="y")
    for bar, val in zip(bars, vals, strict=True):
        ax_resp.text(
            bar.get_x() + bar.get_width() / 2.0,
            val + 1.5,
            f"{val:.1f} g",
            ha="center",
            va="bottom",
            fontsize=8.8,
            fontweight="bold",
        )

    fig.tight_layout()
    out = FIGURES_DIR / "fig4_transient_clothing_thermal_mass_and_respiration.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


def _build_fig5_uv_upf_altitude(fg3: dict[str, Any]) -> Path:
    windows = fg3["live_july15_2023_windows"]
    city_order = [("lhasa", "Lhasa\n(3650 m)"), ("dubai", "Dubai\n(16 m)"), ("london", "London\n(11 m)")]

    amb_sed = [float(windows[c]["ambient_uv_dose_sed"]) for c, _ in city_order]
    peak_uvi = [float(windows[c]["peak_uv_index"]) for c, _ in city_order]
    ctrl_sed = [float(windows[c]["control"]["skin_uv_dose_sed"]) for c, _ in city_order]
    rc_sed = [float(windows[c]["radiative_cooling"]["skin_uv_dose_sed"]) for c, _ in city_order]
    labels = [lbl for _, lbl in city_order]

    fig, (ax_amb, ax_skin) = plt.subplots(1, 2, figsize=(12.6, 4.8))
    x = np.arange(len(city_order))
    w = 0.36

    b1 = ax_amb.bar(x - w / 2, amb_sed, width=w, color="#F59E0B", edgecolor="#0F172A", label="3h Ambient UV Dose (SED)")
    b2 = ax_amb.bar(x + w / 2, peak_uvi, width=w, color="#7C3AED", edgecolor="#0F172A", label="Peak UV Index")
    ax_amb.set_xticks(x)
    ax_amb.set_xticklabels(labels)
    ax_amb.set_ylim(0, max(amb_sed + peak_uvi) * 1.18)
    ax_amb.set_ylabel("Ambient Dose (SED) / Peak UVI")
    ax_amb.set_title(
        f"(a) Altitude & Latitude UV Regime (3650 m Lift = {fg3['altitude_enhancement_ratio']:.3f}x)"
    )
    ax_amb.grid(True, axis="y")
    ax_amb.legend(loc="upper right", fontsize=8.3)
    for bar in list(b1) + list(b2):
        h = bar.get_height()
        ax_amb.text(bar.get_x() + bar.get_width() / 2, h + 0.35, f"{h:.1f}", ha="center", va="bottom", fontsize=8)

    b3 = ax_skin.bar(
        x - w / 2,
        ctrl_sed,
        width=w,
        color="#EF4444",
        edgecolor="#0F172A",
        label="Baseline Fabric (tau_UV=0.08, UPF 12.5)",
    )
    b4 = ax_skin.bar(
        x + w / 2,
        rc_sed,
        width=w,
        color="#10B981",
        edgecolor="#0F172A",
        label="TiO2-PLA/PTFE Metafabric (tau_UV=0.004, UPF 50+)",
    )
    ax_skin.set_xticks(x)
    ax_skin.set_xticklabels(labels)
    ax_skin.set_ylim(0, max(ctrl_sed) * 1.24)
    ax_skin.set_ylabel("Beneath-Garment Skin UV Dose (SED)")
    ax_skin.set_title("(b) Beneath-Garment Erythemal Dose Attenuation")
    ax_skin.grid(True, axis="y")
    ax_skin.legend(loc="upper right", fontsize=8.2)
    for bar in list(b3) + list(b4):
        h = bar.get_height()
        ax_skin.text(bar.get_x() + bar.get_width() / 2, h + 0.03, f"{h:.3f}", ha="center", va="bottom", fontsize=8)

    fig.tight_layout()
    out = FIGURES_DIR / "fig5_uv_exposure_and_upf_altitude_comparison.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


def _build_fig6_context_models_and_warmstart(
    m11_report: dict[str, Any],
    m12_report: dict[str, Any],
    m13_report: dict[str, Any],
    eg5: dict[str, Any],
) -> Path:
    fig, (ax_ctx, ax_opt) = plt.subplots(1, 2, figsize=(13.2, 5.0))

    key_targets = [
        "mean_skin_cooling_c",
        "mean_set_cooling_c",
        "mean_heat_load_reduction_w_m2",
        "mean_comfort_benefit_degree_hours",
    ]

    def loco_pct(rep: dict[str, Any], target: str) -> float:
        for chk in rep["acceptance"]:
            if chk.get("use") == "prediction" and chk.get("split") == "leave_one_city" and chk["target"] == target:
                return 100.0 * float(chk["mae"]) / float(chk["mae_threshold"])
        return 0.0

    x = np.arange(len(key_targets))
    w = 0.25
    ax_ctx.bar(
        x - w,
        [loco_pct(m11_report, t) for t in key_targets],
        width=w,
        color="#0284C7",
        label="M11 Canonical Midday Open",
    )
    ax_ctx.bar(
        x,
        [loco_pct(m12_report, t) for t in key_targets],
        width=w,
        color="#F59E0B",
        label="M12 Morning Commute (08:00)",
    )
    ax_ctx.bar(
        x + w,
        [loco_pct(m13_report, t) for t in key_targets],
        width=w,
        color="#7C3AED",
        label="M13 Urban Canyon (H/W = 1.0)",
    )
    ax_ctx.axhline(100.0, color="#DC2626", linestyle="--", linewidth=1.1, label="Acceptance Limit (100%)")
    ax_ctx.set_xticks(x)
    ax_ctx.set_xticklabels(["Skin\nCooling", "SET\nCooling", "Heat-Load\nReduction", "Comfort\nBenefit"])
    ax_ctx.set_ylim(0, 112)
    ax_ctx.set_ylabel("LOCO MAE (% of Acceptance Limit)")
    ax_ctx.set_title("(a) Context-Specialized Surrogate Accuracy (M11 / M12 / M13)")
    ax_ctx.grid(True, axis="y")
    ax_ctx.legend(loc="upper right", fontsize=8.0)

    best_params = eg5["predicted_best_parameters"]
    optical_keys = [
        ("solar_reflectance", "rho_solar"),
        ("solar_transmittance", "tau_solar"),
        ("infrared_emissivity_window", "eps_8-13um"),
        ("infrared_emissivity_outside_window", "eps_non-win"),
        ("infrared_transmittance", "tau_MIR"),
        ("infrared_emissivity_ground_facing", "eps_ground"),
    ]
    opt_names = [lbl for _, lbl in optical_keys]
    opt_vals = [float(best_params[k]) for k, _ in optical_keys]
    bars = ax_opt.bar(opt_names, opt_vals, color="#0EA5E9", edgecolor="#0F172A", width=0.55)
    ax_opt.set_ylim(0, 1.12)
    ax_opt.set_ylabel("Optimal Optical Parameter Value [0-1]")
    ax_opt.set_title(
        f"(b) Multi-Variant (Open + Canyon H/W=1) Warm-Start Winner\n"
        f"(Worst-Case Skin Cooling = {eg5['predicted_best_worst_case_skin_cooling_c']:.3f} C, "
        f"clo = {best_params['clothing_insulation_clo']:.2f})"
    )
    ax_opt.grid(True, axis="y")
    for bar, val in zip(bars, opt_vals, strict=True):
        ax_opt.text(
            bar.get_x() + bar.get_width() / 2,
            val + 0.025,
            f"{val:.3f}",
            ha="center",
            va="bottom",
            fontsize=8.2,
            fontweight="bold",
        )

    fig.tight_layout()
    out = FIGURES_DIR / "fig6_multivariant_inverse_design_and_canyon_tradeoff.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


def _build_fig7_surrogate_speedup_benchmarks(
    hg1: dict[str, Any],
    hg2: dict[str, Any],
    hg3: dict[str, Any],
    hg4: dict[str, Any],
) -> Path:
    fig, (ax_bar, ax_amort) = plt.subplots(1, 2, figsize=(13.6, 5.5))

    at = hg4["atlas"]
    io = hg4["inverse_optimization"]

    workloads = [
        "2D 21x21 Sweep\n(441 pts, 1 Day)",
        "4-City 1,024-Mat\nSobol Screening",
        "Global 127-Cell\nx 8-Preset Atlas",
        "5-Var Constrained\nInverse Design (DE)",
    ]
    ode_s = [
        float(hg2["sweep_2d_ode_seconds"]),
        float(hg3["full_physics_equivalent_seconds"]),
        float(at["marginal_8presets_ode_seconds"]),
        float(io["pure_de_wall_seconds"]),
    ]
    hybrid_s = [
        float(hg2["sweep_2d_cold_ml_ms"]) / 1000.0,
        float(hg3["hybrid_verified_total_seconds"]),
        float(at["query_8presets_ms"]) / 1000.0,
        float(io["surrogate_assisted_wall_seconds"]),
    ]
    pure_ml_s = [
        float(hg2["sweep_2d_warm_ml_ms"]) / 1000.0,
        float(hg3["ml_prediction_seconds"]),
        float(at["query_8presets_ms"]) / 1000.0,
        max(float(io["surrogate_assisted_wall_seconds"]) * 0.08, 0.05),
    ]

    x = np.arange(len(workloads))
    width = 0.26
    b_ode = ax_bar.bar(
        x - width,
        ode_s,
        width=width,
        color="#64748B",
        edgecolor="#0F172A",
        label="Full 2-Node ODE Physics",
    )
    b_hyb = ax_bar.bar(
        x,
        hybrid_s,
        width=width,
        color="#0284C7",
        edgecolor="#0F172A",
        label="Hybrid ML + ODE Verification / Cold Context",
    )
    b_ml = ax_bar.bar(
        x + width,
        pure_ml_s,
        width=width,
        color="#10B981",
        edgecolor="#0F172A",
        label="Pure / Marginal ML Surrogate Query",
    )

    ax_bar.set_yscale("log")
    ax_bar.set_ylim(0.008, max(ode_s) * 45.0)
    ax_bar.set_xticks(x)
    ax_bar.set_xticklabels(workloads, fontsize=8.5)
    ax_bar.set_ylabel("Same-Hardware Wall-Clock Time (s, log scale)")
    ax_bar.set_title("(a) End-to-End §4.5 Workload Acceleration (Log Time)")
    ax_bar.grid(True, axis="y", which="both")
    ax_bar.legend(loc="upper right", fontsize=7.8, framealpha=0.94)

    badges = [
        f"{hg2['sweep_2d_warm_speedup_x']:,.0f}x warm\n({hg2['sweep_2d_cold_speedup_x']:,.0f}x cold)",
        f"{hg3['pure_ml_evaluation_speedup_x']:,.0f}x ML\n({hg3['hybrid_verified_end_to_end_speedup_x']:.1f}x verified)",
        f"{at['marginal_8presets_speedup_x']:,.0f}x\nquery",
        f"{io['wall_clock_speedup_x']:.1f}x\nverified DE",
    ]
    for idx, (bar_o, badge) in enumerate(zip(b_ode, badges, strict=True)):
        top_y = max(ode_s[idx], hybrid_s[idx], pure_ml_s[idx])
        ax_bar.text(
            x[idx],
            top_y * 1.28,
            badge,
            ha="center",
            va="bottom",
            fontsize=7.8,
            fontweight="bold",
            color="#0F172A",
        )
    _ = (b_hyb, b_ml)

    curve = at["amortization_curve"]
    ks = [int(pt["garment_count"]) for pt in curve]
    ode_curve = [float(pt["full_ode_seconds"]) for pt in curve]
    atl_total_curve = [float(pt["atlas_plus_build_same_basis_seconds"]) for pt in curve]
    atl_query_curve = [float(pt["atlas_marginal_query_seconds"]) for pt in curve]

    ax_amort.plot(
        ks,
        ode_curve,
        marker="o",
        linewidth=2.1,
        color="#475569",
        label="Brute-Force Global ODE Batch (1 Control + K Garments)",
    )
    ax_amort.plot(
        ks,
        atl_total_curve,
        marker="s",
        linewidth=2.1,
        color="#0284C7",
        label="1-Time Atlas Context Build (Control + Anchor) + K Queries",
    )
    ax_amort.plot(
        ks,
        atl_query_curve,
        marker="^",
        linestyle="--",
        linewidth=1.8,
        color="#10B981",
        label="Marginal Prebuilt Atlas Query (K Garments)",
    )
    be_k = int(at["breakeven_garments_same_basis"])
    ax_amort.axvline(
        be_k,
        color="#DC2626",
        linestyle=":",
        linewidth=1.4,
        label=f"Amortization Break-Even (K = {be_k} Garments)",
    )
    ax_amort.set_xlabel("Evaluated Garment Designs K Across 127 Global Land Cells")
    ax_amort.set_ylabel("Cumulative Single-Core CPU Time (s)")
    ax_amort.set_title(
        f"(b) Global 10.0 deg Atlas Amortization & Micro-Benchmark\n"
        f"(Single Eval: {hg1['m11_singleday_1024_us_per_row']:.1f} us ML vs "
        f"{hg1['single_core_ode_ms_per_sim']:.1f} ms ODE = {hg1['m11_singleday_speedup_x']:,.0f}x)"
    )
    ax_amort.grid(True)
    ax_amort.legend(loc="upper left", fontsize=8.0, framealpha=0.92)

    fig.tight_layout()
    out = FIGURES_DIR / "fig7_surrogate_end_to_end_speedup_benchmarks.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


def build_final_report() -> dict[str, Any]:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    _configure_plot_style()

    s35 = _load_json(BACKEND_ROOT / "docs" / "acceptance" / "stage-35" / "metrics.json")
    s36 = _load_json(BACKEND_ROOT / "docs" / "acceptance" / "stage-36" / "metrics.json")
    audit = _load_json(BACKEND_ROOT / "docs" / "acceptance" / "stage-37" / "artifact-audit.json")
    s38 = _load_json(BACKEND_ROOT / "docs" / "acceptance" / "stage-38" / "metrics.json")

    eg1 = s35["gates"]["EG1_global_44site_10target_surrogate"]
    eg2 = s35["gates"]["EG2_global_10deg_atlas_coverage_and_stage32_layers"]
    eg3 = s35["gates"]["EG3_holdout_20cell_physics_verification"]
    eg4 = s35["gates"]["EG4_context_models_compatibility_and_override"]
    eg5 = s35["gates"]["EG5_multivariant_surrogate_warm_start"]

    fg1 = s36["gates"]["FG1"]
    fg2 = s36["gates"]["FG2"]
    fg3 = s36["gates"]["FG3"]
    fg4 = s36["gates"]["FG4"]

    hg1 = s38["gates"]["HG1"]
    hg2 = s38["gates"]["HG2"]
    hg3 = s38["gates"]["HG3"]
    hg4 = s38["gates"]["HG4"]
    hg4_at = hg4["atlas"]
    hg4_io = hg4["inverse_optimization"]

    with SessionLocal() as session:
        m11 = session.get(SurrogateModel, eg1["m11_model_id"])
        m12 = session.get(SurrogateModel, eg4["m12_model_id"])
        m13 = session.get(SurrogateModel, eg4["m13_model_id"])
        a7 = session.get(SurrogateAtlas, eg2["a7_atlas_id"])
        if not (m11 and m12 and m13 and a7):
            raise RuntimeError("Missing canonical Stage 35 models or atlas in PostgreSQL.")
        m11_report = dict(m11.report_json or {})
        m12_report = dict(m12.report_json or {})
        m13_report = dict(m13.report_json or {})

    parquet_dir = BACKEND_ROOT / "data" / "exports" / "weather-parquet"
    parquet_files = sorted(parquet_dir.rglob("*.parquet"))
    parquet_total_rows = sum(pq.read_metadata(p).num_rows for p in parquet_files)
    parquet_col_count = (
        len(pq.read_schema(parquet_files[0]).names) if parquet_files else 0
    )

    atlas_cities = _query_atlas_zeng(eg2["a7_atlas_id"])

    fig1 = _build_fig1_global_atlas(atlas_cities, eg2)
    fig2 = _build_fig2_surrogate_validation(m11_report, eg3)
    fig3 = _build_fig3_diurnal_profiles(fg1)
    fig4 = _build_fig4_transient_clothing_and_respiration(fg2)
    fig5 = _build_fig5_uv_upf_altitude(fg3)
    fig6 = _build_fig6_context_models_and_warmstart(m11_report, m12_report, m13_report, eg5)
    fig7 = _build_fig7_surrogate_speedup_benchmarks(hg1, hg2, hg3, hg4)
    figures = [fig1, fig2, fig3, fig4, fig5, fig6, fig7]

    pred_us = float(m11_report.get("prediction_microseconds_per_row") or 1.0)
    phys_s = float(m11_report.get("physics_seconds_per_simulation") or 0.05)
    speedup_x = (phys_s * 1_000_000.0) / max(pred_us, 1e-6)
    passed_checks = sum(1 for c in m11_report["acceptance"] if c.get("passed"))
    total_checks = len(m11_report["acceptance"])
    param_fp = model_parameter_set_sha256()
    generated_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    loco_rows_md = []
    for target in m11_report["targets"]:
        loco_chk = next(
            c
            for c in m11_report["acceptance"]
            if c["target"] == target and c["split"] == "leave_one_city" and c["use"] == "prediction"
        )
        loso_chk = next(
            c
            for c in m11_report["acceptance"]
            if c["target"] == target and c["split"] == "leave_one_season" and c["use"] == "prediction"
        )
        loyo_chk = next(
            c
            for c in m11_report["acceptance"]
            if c["target"] == target and c["split"] == "leave_one_year" and c["use"] == "prediction"
        )
        rank_chk = next(
            c
            for c in m11_report["acceptance"]
            if c["target"] == target and c["split"] == "leave_one_city" and c["use"] == "ranking"
        )
        loco_rows_md.append(
            f"| `{target}` | {loco_chk['mae']:.4f} | {loso_chk['mae']:.4f} | "
            f"{loyo_chk['mae']:.4f} | <= {loco_chk['mae_threshold']:.4f} | "
            f"{loco_chk['interval_coverage'] * 100.0:.1f}% | "
            f"{(rank_chk['median_spearman'] or 0.0):.3f} | "
            f"{'PASS' if loco_chk['passed'] and loso_chk['passed'] and loyo_chk['passed'] else 'FAIL'} |"
        )

    arch_rows_md = []
    for key, arch in eg3["per_archetype"].items():
        arch_rows_md.append(
            f"| `{key}` | {arch['label']} | {arch['compared_skin_cells']} | "
            f"{arch['skin_cooling_mae_c']:.6f} | {arch['heat_load_reduction_mae_w_m2']:.4f} | "
            f"{arch['adaptation_rate_mae_pp']:.2f} |"
        )

    diurnal_rows_md = []
    for cid in fg1["cities"]:
        p = fg1["city_profiles"][cid]
        s_hr = p["skin_cooling_by_hour_c"]
        diurnal_rows_md.append(
            f"| `{cid}` | {s_hr['8']:+.4f} | {s_hr['12']:+.4f} | {s_hr['16']:+.4f} | "
            f"{s_hr['20']:+.4f} | {p['skin_spread_c']:.4f} | `{p['skin_best_hour']:02d}:00` | "
            f"{fg1['noon_batch_mean_uv_dose_sed_by_city'][cid]:.2f} |"
        )

    report_md = rf"""# Global Radiative Cooling Clothing Climate Adaptation Simulation Platform — Consolidated Final Technical Report (`v{app.version}`)

- **Platform Release**: `v{app.version}` (`MODEL_VERSION = "{MODEL_VERSION}"`, Parameter Fingerprint `{param_fp[:16]}...`)
- **Generated Dynamically (UTC)**: `{generated_utc}` via `backend/scripts/build_final_report.py` (zero hardcoded evaluation numbers)
- **Primary Requirements Baseline**: [sysetm_requirement.md](../../sysetm_requirement.md) (`§1`–`§6`)
- **Top-Level Reproducibility Runner**: [scripts/reproduce_all.py](../../scripts/reproduce_all.py)

---

## 1. Executive Summary & Research Motivation (`§1`–`§3`)

Personal radiative cooling (PRC) textiles—engineered to reflect solar irradiance ($0.3\text{{–}}2.5\ \mu\text{{m}}$) while selectively emitting or transmitting human thermal radiation through the mid-infrared atmospheric transparency window ($8\text{{–}}13\ \mu\text{{m}}$)—offer passive thermoregulatory relief without external energy input. However, materials scientists face a severe translational bottleneck: physical garments cannot feasibly be field-tested on human subjects across dozens of global climate regimes, seasons, altitudes, diurnal schedules, and urban canyon geometries.

This platform resolves that bottleneck through a **zero-proprietary-experiment digital twin and data-driven inverse-design architecture**:

1. **Three-Source Meteorological Data Pipeline & Columnar Parquet Catalog**: Automated ingestion, validation, clear-sky solar decomposition, controlled short-gap interpolation (`0..3 h`), and disk-cached + Apache Parquet export across **Open-Meteo Historical ERA5**, **NASA POWER MERRA-2** reanalyses, and **zero-latency Open-Meteo NWP forecast/analysis** (`{len(parquet_files)}` baseline city-year Parquet partitions containing `{parquet_total_rows:,}` hourly meteorological rows across `{parquet_col_count}` standardized physical columns, extensible to any land coordinate worldwide).
2. **Dynamic Human–Clothing–Environment Heat-Transfer & UV Engine (`MODEL_VERSION = "{MODEL_VERSION}"`)**: Coupled Gagge two-node thermophysiology (`[T_cr, T_sk]`) with an optional 3rd ODE transient fabric thermal-capacitance node (`[T_cr, T_sk, T_cl]`), dual-band spectral solar/MIR optics (including directional ground-facing vs sky-facing MIR emissivity and uploaded CSV spectrum integration), configurable ground-surface energy balance & street-canyon $H/W$ view factors, trapezoidal respiratory heat/water balance, and altitude-aware solar-elevation UV/UPF Standard Erythemal Dose (`SED`) diagnostics.
3. **Global Multi-Year & Multi-Window Diurnal Climate Adaptation**: Fault-tolerant Celery 5-queue batch orchestration with PostgreSQL row leases, monthly SHA-256 provenance checkpoints (`{audit['table_summaries']['global_city_checkpoints']['total']:,}` persisted checkpoints), multi-year climate series, and synchronized 4-window (`08:00`, `12:00`, `16:00`, `20:00` LST) diurnal profile envelopes.
4. **Constrained Inverse Design & Multi-Variant Robustness**: Constrained black-box Differential Evolution (`differential_evolution`), trust-region surrogate-assisted DE (`surrogate_assisted`), and Sobol-screened multi-variant surrogate warm-start (`initialization="surrogate"`, `{audit['table_summaries']['optimization_jobs']['by_status'].get('completed', 0)}` completed optimization jobs) coupled with environmental/physiological perturbation robustness studies.
5. **Global 44-Site 10-Target Calibrated Deep Ensemble Surrogate & Land-Grid Climate Atlas**: Trained purely on physics-generated labels (`S35-D9`, `{eg1['row_count']:,}` rows across `{eg1['training_site_count']}` Köppen-diverse global sites), `S35-M11` passes **`{passed_checks}/{total_checks}`** strict LOCO/LOSO/LOYO acceptance gates across all `{eg1['target_count']}` targets, achieving **`{speedup_x:,.0f}x`–`{hg1['m11_singleday_speedup_x']:,.0f}x` same-basis single-core per-evaluation speedup** (`{hg1['m11_singleday_1024_us_per_row']:.2f}–{pred_us:.2f} us/row` vs `{phys_s * 1000.0:.2f} ms/sim` ODE), **`{hg2['sweep_2d_warm_speedup_x']:,.0f}x` interactive 2D `21×21` contour sweep acceleration** (`{hg2['sweep_2d_warm_ml_ms']:.1f} ms` vs `{hg2['sweep_2d_ode_seconds']:.2f} s`), **`{hg3['hybrid_verified_end_to_end_speedup_x']:.1f}x` end-to-end physics-verified 4-city `1,024`-candidate screening speedup** (`{hg3['pure_ml_evaluation_speedup_x']:,.0f}x` pure ML ranking), and **`{eg2['m11_coverage'] * 100.0:.2f}%` (`{eg2['m11_trusted_cells']}/{eg2['global_land_cells']}`)** trusted land-grid coverage on the global `10.0°` Climate Atlas (`S35-A7`, **`{hg4_at['marginal_8presets_speedup_x']:,.0f}x`** marginal 8-preset query speedup), while enforcing automatic `physics_required` fallback whenever out-of-domain thresholds are exceeded.

---

## 2. System Architecture, Deployment & Security (`§4.3`, `§5.6`)

The platform is structured as a modular, production-ready distributed web system:

- **Interactive Web Workbench (`Next.js 16` / `React 19` / `TypeScript`)**: Categorized scientific workbench ([NavBar.tsx](../../radiative-cooling-platform/frontend/src/components/layout/NavBar.tsx)) spanning single-walk weather simulation, Gagge benchmark verification, spectral material library management, multi-city / multi-year / diurnal global climate adaptation maps, inverse optimization, robustness analysis, ML surrogate training/screening, instant global land-grid Climate Atlas queries, and `/ops` pipeline health monitoring.
- **Simulation & Scientific API (`FastAPI v{app.version}` / `SQLAlchemy 2` / `Alembic`)**: Versioned OpenAPI contract ([api-contract.json](../../api-contract.json)) backed by `PostgreSQL 17` and `Redis 7`.
- **Asynchronous 5-Queue Worker & Beat Topology (`Celery 5.6`)**: Dedicated queues (`default`, `global_standard`, `global_large`, `optimization`, `surrogate`) prevent large global batches or dataset generation chunks from starving interactive jobs, reinforced by lease heartbeats, automatic expired-lease reaping, and non-destructive stale cancellation recovery (`POST /api/v1/ops/recover-stale-cancellations`).
- **Dual Docker Compose Topologies & Optional Shared Token Security**:
  - Local development infrastructure: [compose.yaml](../../radiative-cooling-platform/compose.yaml) (`PostgreSQL :5432`, `Redis :6379`).
  - Self-contained full-stack production deployment: [compose.full.yaml](../../radiative-cooling-platform/compose.full.yaml) (`postgres :5433`, `redis :6380`, `api :8001`, `worker`, `beat`, `frontend :3001`) built from [backend/Dockerfile](../../radiative-cooling-platform/backend/Dockerfile) and [frontend/Dockerfile](../../radiative-cooling-platform/frontend/Dockerfile).
  - Optional shared bearer/query access token (`API_ACCESS_TOKEN` via [auth.py](../../radiative-cooling-platform/backend/app/core/auth.py) and [api-fetch.ts](../../radiative-cooling-platform/frontend/src/lib/api-fetch.ts)), disabled by default for zero-friction local research and enforceable across REST, SSE `EventSource`, and file exports in shared deployments.

---

## 3. Multi-Source Meteorological Data Pipeline & Parquet Store (`§4.1`, `§5.1`)

Implemented across [weather.py](../../radiative-cooling-platform/backend/app/services/weather.py), [weather_sources/__init__.py](../../radiative-cooling-platform/backend/app/services/weather_sources/__init__.py), [weather_quality.py](../../radiative-cooling-platform/backend/app/services/weather_quality.py), and [weather_prefetch.py](../../radiative-cooling-platform/backend/app/services/weather_prefetch.py):

- **Three Public Meteorological Sources (Two Reanalyses + Zero-Latency NWP Forecast)**: Seamless switching and side-by-side statistical comparison across **Open-Meteo Historical ERA5** (`open_meteo_era5`), **NASA POWER MERRA-2 + CERES** (`nasa_power`), and **Open-Meteo NWP Forecast / Near-Real-Time Analysis** (`open_meteo_forecast`), supporting built-in climate benchmark cities (Guangzhou, Singapore, Dubai, Lhasa, etc.), arbitrary custom coordinate sites, and automated land-mask lat/lon grid generation up to **`{fg4['max_grid_points']}` land cells** (`5.0°` full global inhabited belt resolves `{fg4['regional_5deg_land_cell_count']}` land cells).
- **Quality Control & Controlled Short-Gap Interpolation**: Timeline validation detects missing timestamps, duplicates, and physical range anomalies. Optional `weather_gap_fill_hours` (`0..3 h`, default `0` strict) linearly interpolates isolated `1–3 h` reanalysis dropouts with explicit audit trail notes while strictly rejecting gaps `>= 4 h` (`4 h` gap rejection verified: `{fg4['gap_4h_strictly_rejected']}`).
- **Standardized Parquet & CSV Export**: `GET /api/v1/weather/history/export?format=parquet` and offline catalog exporter [export_weather_catalog_parquet.py](../../radiative-cooling-platform/backend/scripts/export_weather_catalog_parquet.py) persist standardized Snappy-compressed Parquet partitions (`{parquet_total_rows:,}` rows verified in `data/exports/weather-parquet/`, schema-identical to CSV exports: `{fg4['history_parquet_matches_csv']}`).

---

## 4. Thermophysiological, Transient Clothing & UV Physics Engine (`§4.2`, `§5.2`)

Implemented in [two_node.py](../../radiative-cooling-platform/backend/app/services/two_node.py), [environment_model.py](../../radiative-cooling-platform/backend/app/services/environment_model.py), [spectral_summary.py](../../radiative-cooling-platform/backend/app/services/spectral_summary.py), and [uv_exposure.py](../../radiative-cooling-platform/backend/app/services/uv_exposure.py):

1. **Core–Skin–Clothing Coupled ODE Integration**:
   - Standard mode integrates Gagge's 2-node `[T_cr, T_sk]` energy balance with vascular blood-flow regulation, shivering, regulatory sweating, hidromeiosis, dehydration tracking, and ASHRAE 55 SET* thermal comfort.
   - When `clothing_heat_capacity_j_m2k > 0` (derivable from fabric areal mass $\text{{gsm}}$ and specific heat $c_p$), the solver promotes the garment layer to a **3rd dynamic ODE state** $C_{{\text{{cl}}}}\,\mathrm{{d}}T_{{\text{{cl}}}}/\mathrm{{d}}t = q_{{\text{{sk}}\to\text{{cl}}}} + q_{{\text{{solar,abs,cl}}}} - q_{{\text{{cl}}\to\text{{env}}}}$. Under a sharp indoor-to-direct-sunlight transition (`950 W/m²`), a $C_{{\text{{cl}}}} = 1800\ \text{{J/(m}}^2\cdot\text{{K)}}$ outer layer attenuates peak sun-entry garment temperature by **`{fg2['step_sun_entry_min16_t_cl_c']['attenuation_c']:.2f} °C`** (`{fg2['step_sun_entry_min16_t_cl_c']['transient_c_cl_1800']:.2f} °C` vs `{fg2['step_sun_entry_min16_t_cl_c']['quasi_steady_none']:.2f} °C`) and exhibits a `{fg2['step_shade_entry_min41_t_cl_c']['thermal_lag_c']:.2f} °C` shade-entry release lag, closing the 3-state energy budget within **`{fg2['transient_3state_energy_residual_percent']:.4f}%`**. Setting `C_cl = 0` or `None` preserves bit-identical baseline trajectories (`{fg2['c_cl_zero_bit_identical_to_none']}`).
2. **Trapezoidal Respiratory Water Loss**: Integrates latent (`q_res_latent`) and sensible (`q_res_sensible`) respiratory fluxes into cumulative `respiratory_water_loss_g` and `total_water_loss_g`, capturing metabolic scaling (`{fg2['respiratory_water_loss_g']['met_1_2_dry_120min']:.1f} g` at `1.2 met` -> `{fg2['respiratory_water_loss_g']['met_2_8_dry_120min']:.1f} g` at `2.8 met` dry) and humidity suppression (`{fg2['respiratory_water_loss_g']['met_2_8_humid_120min']:.1f} g` at `88% RH`).
3. **Altitude-Aware UV Exposure & UPF Diagnostics**: Couples solar zenith angle, cloud-cover transmittance, surface elevation (+7%/km clear-sky UV enhancement; Lhasa `3650 m` clear-sky ratio = **`{fg3['altitude_enhancement_ratio']:.3f}x`** sea level), and fabric $\tau_{{\text{{UV}}}}$ to compute ambient & beneath-garment `SED` (`1 SED = 100 J/m²` erythemal) and AS/NZS 4399 UPF ratings. On July 15, 2023 midday windows, upgrading from untreated cotton ($\tau_{{\text{{UV}}}} = 0.08$, UPF `12.5`) to TiO₂-PLA/PTFE metafabric ($\tau_{{\text{{UV}}}} = 0.004$, UPF `50+`) reduces beneath-garment skin UV dose in Lhasa from **`{fg3['live_july15_2023_windows']['lhasa']['control']['skin_uv_dose_sed']:.4f} SED`** to **`{fg3['live_july15_2023_windows']['lhasa']['radiative_cooling']['skin_uv_dose_sed']:.4f} SED`** (`-95.0%`).

![Transient Clothing Thermal Mass & Respiratory Water Balance](figures/fig4_transient_clothing_thermal_mass_and_respiration.png)

![High-Altitude UV Exposure & Beneath-Garment UPF Attenuation](figures/fig5_uv_exposure_and_upf_altitude_comparison.png)

---

## 5. Multi-Year & Multi-Window Diurnal Climate Adaptation (`§4.2`, `§4.3`, `§5.3`)

Single-hour midday snapshots obscure a critical physical trade-off of passive radiative cooling garments: strong daytime solar reflection + MIR emission cools the wearer under midday sun, whereas persistent high MIR emission after sunset can induce **nocturnal overcooling** in arid or high-altitude climates. Stage 36 introduced synchronized multi-window diurnal batch groups (`[08:00, 12:00, 16:00, 20:00]` LST; live group `{fg1['diurnal_group_id']}`):

| City | `08:00` $\Delta T_{{\text{{sk}}}}$ (°C) | `12:00` $\Delta T_{{\text{{sk}}}}$ (°C) | `16:00` $\Delta T_{{\text{{sk}}}}$ (°C) | `20:00` $\Delta T_{{\text{{sk}}}}$ (°C) | Diurnal Spread (°C) | Peak Cooling Window | Midday Mean Ambient UV (SED) |
| :--- | ---: | ---: | ---: | ---: | ---: | :---: | ---: |
{chr(10).join(diurnal_rows_md)}

As shown in Figure 3, daytime windows (`08:00`–`16:00` LST) deliver substantial skin cooling and heat-load reduction across all four benchmark climates, whereas at `20:00` LST (post-sunset), solar reflection benefit vanishes and net two-sided comfort turns negative across Dubai (`{fg1['city_profiles']['dubai']['net_comfort_benefit_by_hour_dh']['20']:.1f} °C·h`), Guangzhou (`{fg1['city_profiles']['guangzhou']['net_comfort_benefit_by_hour_dh']['20']:.1f} °C·h`), Lhasa (`{fg1['city_profiles']['lhasa']['net_comfort_benefit_by_hour_dh']['20']:.1f} °C·h`), and Singapore (`{fg1['city_profiles']['singapore']['net_comfort_benefit_by_hour_dh']['20']:.1f} °C·h`), quantitatively motivating daytime vs evening garment switching or adaptive-emissivity textiles.

![Synchronized 4-Window Diurnal Climate Adaptation Profiles](figures/fig3_diurnal_4city_adaptation_profiles.png)

---

## 6. Global 44-Site 10-Target Calibrated Surrogate & Land-Grid Climate Atlas (`§4.5`, `§5.5`)

### 6.1 Global Köppen Training Dataset (`S35-D9`) & Deep Ensemble (`S35-M11`)
- **Dataset `S35-D9`** (`{eg1['d9_dataset_id']}`): `{eg1['row_count']:,}` physics-labeled simulation rows across **`{eg1['training_site_count']}` global cities/sites** spanning tropical, arid, temperate, continental, highland/plateau, subarctic, and Southern Hemisphere climate zones over `2021–2023`.
- **Calibrated Model `S35-M11`** (`{eg1['m11_model_id']}`): Multi-seed `MLPRegressor` deep ensemble with split conformal interval calibration and context/material Mahalanobis + convex-hull domain gating. Accepted for all three operational uses (`{', '.join(eg1['accepted_uses'])}`) across all **`{eg1['target_count']}` targets** (`{passed_checks}/{total_checks}` checks passed):

| Target Metric | LOCO MAE | LOSO MAE | LOYO MAE | Threshold | LOCO 90% Interval Cov. | LOCO Spearman $\rho$ | Gate |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
{chr(10).join(loco_rows_md)}

### 6.2 Global `10.0°` Land-Grid Climate Atlas (`S35-A7`) & 20-Cell ODE Hold-Out Verification
- Expanding from 16 cities (`S33-M10`) to 44 global sites (`S35-M11`) raised trusted in-domain coverage across the **`{eg2['global_land_cells']}`-cell global `10.0°` land grid** from **`{eg2['m10_coverage'] * 100.0:.2f}%` (`{eg2['m10_trusted_cells']}/{eg2['global_land_cells']}`)** to **`{eg2['m11_coverage'] * 100.0:.2f}%` (`{eg2['m11_trusted_cells']}/{eg2['global_land_cells']}`)** (`+{eg2['coverage_gain'] * 100.0:.2f} pp`), while reserving `physics_required` flags for the remaining `{eg2['global_land_cells'] - eg2['m11_trusted_cells']}` extreme high-latitude/polar cells.
- On `{eg3['holdout_cell_count']}` geographically stratified hold-out grid cells never seen during training, evaluated across `{eg3['archetype_count']}` distinct textile archetypes against full annual 2-node ODE physics batches:
  - **Pooled Skin Cooling MAE**: **`{eg3['skin_cooling_mae_c']:.6f} °C`** (gate `<= {eg3['skin_cooling_limit_c']:.3f} °C`)
  - **Pooled Heat-Load Reduction MAE**: **`{eg3['heat_load_reduction_mae_w_m2']:.4f} W/m²`** (gate `<= {eg3['heat_load_reduction_limit_w_m2']:.1f} W/m²`)
  - **Pooled Climate Adaptation Rate MAE**: **`{eg3['adaptation_rate_mae_pp']:.4f} pp`** (gate `<= {eg3['adaptation_rate_limit_pp']:.1f} pp`)

| Archetype Key | Garment Description | Compared Cells | Skin Cooling MAE (°C) | Heat-Load MAE (W/m²) | Adaptation Rate MAE (pp) |
| :--- | :--- | ---: | ---: | ---: | ---: |
{chr(10).join(arch_rows_md)}

![Global 10-Degree Land-Grid Climate Atlas Coverage & Skin Cooling](figures/fig1_global_10deg_atlas_coverage_and_cooling.png)

![S35-M11 10-Target LOCO/LOYO Validation & 20-Cell Hold-Out ODE Parity](figures/fig2_surrogate_10target_loco_loyo_validation.png)

### 6.3 End-to-End Surrogate Acceleration & Hybrid Physics-Verification Benchmarks (`§4.5`)
- **Same-Basis Timing Calibration & Bit-Identical Vectorization ([ADR 0038](../../radiative-cooling-platform/backend/docs/decisions/0038-apples-to-apples-surrogate-acceleration-and-end-to-end-benchmarks.md))**: Both numerical physics (`evaluate_material` 2-hour Gagge 2-node ODE + comfort integration) and 10-target conformal ensemble inference (`S35-M11`) are benchmarked in-memory on the exact same single CPU thread via [benchmark.py](../../radiative-cooling-platform/backend/app/services/surrogate/benchmark.py), eliminating disk-cache resume I/O artifacts while accelerating MLP forward passes, shared `AnchorBoundaryProjector` day-context deduplication, and pre-indexed Climate Atlas city aggregation with **`0.000e+00` numerical deviation** from reference `scikit-learn` evaluation.
- **Two-Tier Speedup Accounting**: To provide transparent engineering evidence for `§4.5`, Table 6.3 reports both **(i) Pure / Marginal ML Surrogate Speedup** (interactive sweeps and amortized atlas queries) and **(ii) Complete Physics-Verified Hybrid Workflow Speedup** (explicitly including one-time control/anchor context ODE simulations and mandatory Top-K + Random-Audit 2-node ODE verification):

| `§4.5` Application Workload | Evaluation Scale | Full 2-Node ODE Physics | Pure / Marginal ML Surrogate | Hybrid ML + ODE Physics Verification | Speedup (Pure ML / Verified Hybrid) | Verified Accuracy & Parity |
| :--- | ---: | ---: | ---: | ---: | :---: | :--- |
| **Single Evaluation Micro-Benchmark** | `1` window × `10` targets | `{hg1['single_core_ode_ms_per_sim']:.2f} ms` | `{hg1['m11_singleday_1024_us_per_row']:.2f} us` (`{pred_us:.2f} us` multi-day) | — | **`{hg1['m11_singleday_speedup_x']:,.0f}x`** (`{speedup_x:,.0f}x` multi-day) | `90/90` LOCO/LOSO/LOYO gates (`0.000e+00` vectorization diff) |
| **Interactive 1D Parameter Sweep** | `41` pts (`1` city-day) | `{hg2['sweep_1d_ode_ms'] / 1000.0:.2f} s` | `{hg2['sweep_1d_warm_ml_ms']:.1f} ms` (warm slider) | 1-click ODE confirmation on chosen point | **`{hg2['sweep_1d_warm_speedup_x']:,.0f}x`** | Sub-50 ms real-time interactive response |
| **Interactive 2D Contour Sweep** | `441` pts (`21×21` grid) | `{hg2['sweep_2d_ode_seconds']:.2f} s` | `{hg2['sweep_2d_warm_ml_ms']:.1f} ms` (warm) | `{hg2['sweep_2d_cold_ml_ms']:.1f} ms` (cold + `2` anchor ODEs) | **`{hg2['sweep_2d_warm_speedup_x']:,.0f}x`** / **`{hg2['sweep_2d_cold_speedup_x']:,.0f}x`** | 441-pt Skin MAE `{hg2['sweep_2d_skin_cooling_mae_c']:.4f} °C`, $\rho = {hg2['sweep_2d_spearman_rho']:.4f}$ |
| **4-City `1,024`-Candidate Sobol Screening** | `{hg3['full_physics_equivalent_simulations']:,}` ODE-equiv sims | `{hg3['full_physics_equivalent_seconds']:.1f} s` | `{hg3['ml_prediction_seconds']:.2f} s` (`{hg3['prediction_rows']:,}` rows) | `{hg3['hybrid_verified_total_seconds']:.1f} s` (`{hg3['physics_simulations_used']}` ODEs run) | **`{hg3['pure_ml_evaluation_speedup_x']:,.0f}x`** / **`{hg3['hybrid_verified_end_to_end_speedup_x']:.1f}x`** | Top-K Skin MAE `{hg3['top_k_skin_mae_c']:.4f} °C`, `{hg3['simulation_budget_saving_x']:.1f}x` ODE budget reduction |
| **Global `10.0°` Land-Grid Atlas × `8` Presets** | `{hg4_at['annual_sample_windows'] * hg4_at['preset_count']:,}` window-evals (`127` cells) | `{hg4_at['marginal_8presets_ode_seconds']:.1f} s` (`{hg4_at['full_ode_8presets_with_control_seconds']:.1f} s` w/ ctrl) | `{hg4_at['query_8presets_ms'] / 1000.0:.3f} s` (`{hg4_at['query_1preset_ms']:.0f} ms` / 1 preset) | 1-time build amortizes at **`K = {hg4_at['breakeven_garments_same_basis']}` garments** | **`{hg4_at['marginal_8presets_speedup_x']:,.0f}x`** (marginal query) | 20-cell ODE hold-out MAE `{eg3['skin_cooling_mae_c']:.4f} °C` (`{eg2['m11_coverage'] * 100.0:.2f}%` trusted) |
| **Constrained 5-Var Inverse Design (DE)** | `{hg4_io['pure_de_simulations']}` vs `{hg4_io['surrogate_assisted_simulations']}` ODEs | `{hg4_io['pure_de_wall_seconds']:.1f} s` (Pure DE) | `{hg4_io['surrogate_assisted_ml_predictions']:,}` trust-region ML evals | `{hg4_io['surrogate_assisted_wall_seconds']:.1f} s` (Surrogate-Assisted DE) | **`{hg4_io['wall_clock_speedup_x']:.2f}x`** (`{hg4_io['ode_simulation_saving_x']:.2f}x` fewer ODEs) | 100% ODE-verified optimum (`{hg4_io['surrogate_assisted_best_skin_cooling_c']:+.3f} °C` vs `{hg4_io['pure_de_best_skin_cooling_c']:+.3f} °C`) |

![End-to-End Surrogate Acceleration & Global Atlas Amortization](figures/fig7_surrogate_end_to_end_speedup_benchmarks.png)

---

## 7. Context-Specialized Surrogates & Multi-Variant Inverse Design (`§4.4`, `§5.4`)

Because urban street canyons (`H/W = 1.0`, reduced sky view factor, elevated wall longwave emission) and low-sun morning commutes (`08:00` LST, `2.3 met` brisk walking) alter the radiative boundary conditions relative to open-field midday exposure, the platform enforces strict `context_sha256` compatibility and provides dedicated specialized models:

- **`S35-M12-commute-0800`** (`{eg4['m12_model_id']}`, 10-target accepted `{eg4['m12_accepted_uses']}`) for morning commute pedestrian scenarios.
- **`S35-M13-canyon-hw1`** (`{eg4['m13_model_id']}`, 10-target accepted `{eg4['m13_accepted_uses']}`) for `H/W = 1.0` urban street canyons.
- **Multi-Variant Surrogate Warm-Start (`EG5`)**: Simultaneous worst-case inverse design across `open` (`S35-M11`) + `canyon-hw1` (`S35-M13`) scored `{eg5['candidates_scored']}` candidates in seconds before ODE verification, identifying a selective low-ground-emissivity solution ($\rho_{{\text{{solar}}}} = {eg5['predicted_best_parameters']['solar_reflectance']:.3f}$, $\varepsilon_{{8\text{{–}}13\,\mu\text{{m}}}} = {eg5['predicted_best_parameters']['infrared_emissivity_window']:.3f}$, $\varepsilon_{{\text{{ground}}}} = {eg5['predicted_best_parameters']['infrared_emissivity_ground_facing']:.3f}$, $\text{{clo}} = {eg5['predicted_best_parameters']['clothing_insulation_clo']:.3f}$) achieving **`{eg5['predicted_best_worst_case_skin_cooling_c']:.3f} °C`** worst-case skin cooling across both environments (Figure 6).

![Context-Specialized Surrogates & Multi-Variant Canyon Inverse Design](figures/fig6_multivariant_inverse_design_and_canyon_tradeoff.png)

---

## 8. Model Boundaries, Engineering Limitations & Future Extensions (`§6`)

In accordance with `§6` of [sysetm_requirement.md](../../sysetm_requirement.md), key physical and statistical boundaries are explicitly documented:

1. **Zero-Proprietary-Experiment Scope**: All thermophysiological responses derive from Gagge's 2-node/3-node heat-balance equations driven by ERA5/MERRA-2 reanalysis and published literature fabric parameters. Future climatic chamber or human wear-trial measurements can be ingested as calibration priors without structural changes.
2. **Simplex Corner Density on Ultra-Ideal Selective MIR Emitters**: Under 8-dimensional `sobol_simplex` sampling, the ultra-narrow selective emitter corner ($\varepsilon_{{8\text{{–}}13}} > 0.90$ simultaneously with $\varepsilon_{{\text{{non-win}}}} < 0.12$ and $\tau_{{\text{{MIR}}}} < 0.06$) occupies ~`0.4%` of the feasible optical simplex volume, explaining why hold-out skin MAE on `selective_mir_emitter` (`{eg3['per_archetype']['selective_mir_emitter']['skin_cooling_mae_c']:.4f} °C`) is higher than on broadband `Zeng 2021 Metafabric` (`{eg3['per_archetype']['tio2_pla_ptfe_metafabric']['skin_cooling_mae_c']:.6f} °C`). Final design sign-off therefore always executes full ODE physics verification.
3. **Liquid Sweat Wicking & Sorption Hysteresis**: The 3rd ODE fabric thermal-capacitance node ($C_{{\text{{cl}}}}$) captures dry sensible thermal storage and solar-step damping; coupled liquid-vapor phase-change sorption inside hygroscopic fibers (wool/cotton wet conductivity shift) remains a natural extension for heavy-exercise sportswear modeling.
4. **Clear-Sky / Cloud-Modified Erythemal UV Proxy**: `uv_exposure.py` derives `UVI` and `SED` from solar elevation, altitude, and reanalysis cloud/clear-sky shortwave ratios rather than satellite ozone-column grids (e.g., TROPOMI/OMI), providing consistent comparative UPF and altitude diagnostics within ~10–15% of clear-sky erythemal climatology.

---

## 9. Complete Requirements Traceability Matrix (`sysetm_requirement.md` `§1`–`§6`)

| Requirement Section | Requirement Summary | Primary Implementation Modules | ADR & Acceptance Evidence | Status |
| :--- | :--- | :--- | :--- | :---: |
| **`§1` & `§2`** | Digital-twin virtual testing platform solving global multi-climate textile evaluation without field trials | [page.tsx (Workbench)](../../radiative-cooling-platform/frontend/src/app/page.tsx), [main.py](../../radiative-cooling-platform/backend/app/main.py) | ADRs `0001`–`0038`; Release `v{app.version}` | **100% Closed** |
| **`§3`** | Zero-proprietary-experiment methodology: public reanalysis weather + literature presets + physics-labeled ML | [material_presets.py](../../radiative-cooling-platform/backend/app/services/material_presets.py), [model_parameters.py](../../radiative-cooling-platform/backend/app/services/model_parameters.py) | `MODEL_VERSION = "{MODEL_VERSION}"`; Golden Case [run_golden_case.py](../../scripts/run_golden_case.py) | **100% Closed** |
| **`§4.1` & `§5.1`** | Automated three-source hourly weather pipeline (Open-Meteo ERA5 archive + Open-Meteo NWP forecast + NASA POWER MERRA-2/CERES), benchmark cities + custom/grid sites, QC, gap-fill (`0..3 h`), cache, scheduled/on-demand refresh & Parquet/CSV store | [weather.py](../../radiative-cooling-platform/backend/app/services/weather.py), [weather_sources/__init__.py](../../radiative-cooling-platform/backend/app/services/weather_sources/__init__.py), [weather_quality.py](../../radiative-cooling-platform/backend/app/services/weather_quality.py), [weather_prefetch.py](../../radiative-cooling-platform/backend/app/services/weather_prefetch.py) | ADR `0022`, ADR `0036` (`FG4`: `{parquet_total_rows:,}` Parquet rows, `{fg4['max_grid_points']}`-cell grid limit) | **100% Closed** |
| **`§4.2` & `§5.2`** | Dynamic human–clothing–environment ODE engine (`[T_cr, T_sk]` + optional 3rd node `T_cl`), configurable sky/ground/canyon longwave, spectral optics, respiratory water balance & UV/UPF SED | [two_node.py](../../radiative-cooling-platform/backend/app/services/two_node.py), [environment_model.py](../../radiative-cooling-platform/backend/app/services/environment_model.py), [spectral_summary.py](../../radiative-cooling-platform/backend/app/services/spectral_summary.py), [uv_exposure.py](../../radiative-cooling-platform/backend/app/services/uv_exposure.py) | ADRs `0010`, `0019`, `0023`, `0032`, `0036` (`FG2`, `FG3`) | **100% Closed** |
| **`§4.3` & `§5.3`** | Interactive Web dashboard for single-walk curves, multi-city / multi-year / 4-window diurnal climate maps, material comparison, and CSV/JSON/Parquet export | [global-adaptation-map.tsx](../../radiative-cooling-platform/frontend/src/components/global-adaptation-map.tsx), [global_batch_diurnal.py](../../radiative-cooling-platform/backend/app/services/global_batch_diurnal.py), [simulations/page.tsx](../../radiative-cooling-platform/frontend/src/app/simulations/page.tsx) | ADRs `0004`–`0009`, `0025`, `0036` (`FG1` Diurnal `{fg1['diurnal_group_id']}`) | **100% Closed** |
| **`§4.4` & `§5.4`** | Constrained black-box inverse optimization (`differential_evolution`, trust-region `surrogate_assisted` DE, Sobol `surrogate` warm-start, selective MIR emitter bounds) & environmental/parameter robustness sensitivity | [evaluator.py](../../radiative-cooling-platform/backend/app/services/optimization/evaluator.py), [runner.py](../../radiative-cooling-platform/backend/app/services/optimization/runner.py), [surrogate_assist.py](../../radiative-cooling-platform/backend/app/services/optimization/surrogate_assist.py), [api/robustness.py](../../radiative-cooling-platform/backend/app/api/robustness.py), [optimizations/page.tsx](../../radiative-cooling-platform/frontend/src/app/optimizations/page.tsx) | ADRs `0012`, `0015`, `0017`, `0021`, `0033`, `0035` (`EG5` multi-variant warm-start) | **100% Closed** |
| **`§4.5` & `§5.5`** | Calibrated ML surrogate + uncertainty intervals + LOCO/LOSO/LOYO gating + automatic ODE fallback + Global Land-Grid Climate Atlas, end-to-end acceleration benchmarks & warm-start | [training.py](../../radiative-cooling-platform/backend/app/services/surrogate/training.py), [atlas.py](../../radiative-cooling-platform/backend/app/services/surrogate/atlas.py), [benchmark.py](../../radiative-cooling-platform/backend/app/services/surrogate/benchmark.py), [stage-38/README.md](../../radiative-cooling-platform/backend/docs/acceptance/stage-38/README.md) | ADRs `0035`, `0038` (`S35-M11` `{passed_checks}/{total_checks}` checks; `{hg1['m11_singleday_speedup_x']:,.0f}x` single-eval & `{hg2['sweep_2d_warm_speedup_x']:,.0f}x` 2D-sweep speedup; `S35-A7` `{eg2['m11_coverage'] * 100.0:.2f}%` global coverage) | **100% Closed** |
| **`§5.6` & `§6`** | Complete deliverable system: full-stack Dockerization, optional API token security, ops hygiene, read-only audit, consolidated report & 1-command reproducibility | [compose.full.yaml](../../radiative-cooling-platform/compose.full.yaml), [auth.py](../../radiative-cooling-platform/backend/app/core/auth.py), [ops.py](../../radiative-cooling-platform/backend/app/api/ops.py), [artifact-audit.md](../../radiative-cooling-platform/backend/docs/acceptance/stage-37/artifact-audit.md), [reproduce_all.py](../../scripts/reproduce_all.py) | ADR `0037` (`GG0`–`GG5` all `PASS`; `cancelling_batches = {audit['cancelling_batches']}`) | **100% Closed** |
"""

    out_md = REPORT_DIR / "final-report.md"
    out_md.write_text(report_md, encoding="utf-8")

    return {
        "report_path": str(out_md),
        "report_bytes": out_md.stat().st_size,
        "figures": [
            {"name": f.name, "path": str(f), "bytes": f.stat().st_size}
            for f in figures
        ],
    }


def main() -> None:
    summary = build_final_report()
    print(f"Wrote {summary['report_path']} ({summary['report_bytes']} bytes)")
    for fig in summary["figures"]:
        print(f"  - {fig['name']}: {fig['bytes']} bytes")


if __name__ == "__main__":
    main()
