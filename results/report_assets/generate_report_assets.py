#!/usr/bin/env python3
"""Regenerate report figures and tables from documented result transcriptions.

No BART command, reconstruction, parameter search or new experiment is run.
Requires matplotlib; other dependencies are from the Python standard library.
"""
from __future__ import annotations

import csv
import json
import platform
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
FIGURES = HERE / "figures"
TABLES = HERE / "tables"
COMMIT = "7b8e8d632cfe458ac9bd9b8790a59474fed82a55"


def read_csv(name):
    with (DATA / name).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def markdown_table(headers, rows):
    def cell(value):
        return str(value).replace("|", "\\|").replace("\n", " ")
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    lines.extend("| " + " | ".join(cell(v) for v in row) + " |" for row in rows)
    return "\n".join(lines)


def save_figure(fig, stem):
    fig.savefig(FIGURES / f"{stem}.png", dpi=300, facecolor="white")
    fig.savefig(FIGURES / f"{stem}.pdf", facecolor="white", metadata={"Title": stem})
    plt.close(fig)


def runtime_workflow():
    fig, ax = plt.subplots(figsize=(6.5, 5.5))
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")
    border = "#263A4F"
    fill = "#EFF4F8"
    def box(x, y, w, h, text, color=fill, size=11):
        ax.add_patch(FancyBboxPatch((x-w/2, y-h/2), w, h,
                                   boxstyle="round,pad=0.006,rounding_size=0.012",
                                   linewidth=0.9, edgecolor=border, facecolor=color))
        ax.text(x, y, text, ha="center", va="center", fontsize=size, linespacing=1.12)
    def arrow(start, end, style="arc3,rad=0"):
        ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=11,
                                    linewidth=1, color=border, connectionstyle=style))
    box(.50, .935, .91, .095,
        "Prepared BART pair (.hdr + .cfl)\nUser-selected reconstruction parameters")
    box(.50, .790, .91, .095,
        "Validate input and configuration\nRecord software environment")
    arrow((.50, .881), (.50, .844))
    box(.225, .592, .345, .145,
        "Fully sampled 2D or 3D\nSingle channel\nUnitary inverse FFT", "#FFFFFF")
    box(.710, .622, .490, .105,
        "3D CS\nSupplied mask or BART pattern + checks")
    box(.710, .456, .490, .115,
        "Supplied sensitivities or ESPIRiT ecalib\nOne map set + compatibility checks")
    box(.710, .300, .490, .090,
        "PICS\nWavelet regularization")
    arrow((.225, .737), (.225, .672))
    arrow((.710, .737), (.710, .681))
    arrow((.710, .563), (.710, .521))
    arrow((.710, .392), (.710, .352))
    box(.50, .180, .91, .080, "Validate reconstruction output", "#FFFFFF")
    arrow((.225, .513), (.225, .227))
    arrow((.710, .249), (.710, .227))
    box(.50, .058, .91, .090,
        "Retain outputs, intermediate pairs and logs\nRecord commands, effective settings and outcomes in JSON")
    arrow((.50, .134), (.50, .110))
    save_figure(fig, "figure1_runtime_workflow")


def intervention_bars(rows):
    fig, ax = plt.subplots(figsize=(6.5, 3.55))
    fig.subplots_adjust(left=.255, right=.985, top=.84, bottom=.19)
    labels = ["Cartesian 2D", "Cartesian 3D", "Original 3D CS", "Extended 3D CS"]
    ys = [3, 2, 1, 0]
    height = .28
    manual = [int(row["manual_actions"]) for row in rows]
    automated = [int(row["automated_actions"]) for row in rows]
    ax.barh([y+.17 for y in ys], manual, height=height, label="Manual",
            color="white", hatch="////", edgecolor="#263A4F", linewidth=.9)
    ax.barh([y-.17 for y in ys], automated, height=height, label="Automated",
            color="#315E82", edgecolor="#263A4F", linewidth=.9)
    for y, m, a in zip(ys, manual, automated):
        ax.text(m+.15, y+.17, str(m), va="center", fontsize=11)
        ax.text(a+.15, y-.17, str(a), va="center", fontsize=11)
        percent = 100 * (m-a)/m
        label = f"{percent:.2f}%" if percent != round(percent) else f"{percent:.0f}%"
        ax.text(11.95, y-.17, label+" fewer", va="center", ha="right", fontsize=10.5)
    ax.set_yticks(ys, labels)
    ax.set_xlim(0, 12)
    ax.set_xticks(range(0, 13, 2))
    ax.set_xlabel("Counted operator actions", labelpad=5)
    ax.set_ylim(-.60, 3.65)
    ax.xaxis.grid(True, color="#DDDDDD", linewidth=.6)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0, pad=8)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#888888")
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.00), ncol=2,
              frameon=False, handlelength=1.8, columnspacing=1.7, borderaxespad=0)
    save_figure(fig, "figure2_operator_actions")


def build_tables(counts):
    results = []
    for row in counts:
        m, a = int(row["manual_actions"]), int(row["automated_actions"])
        results.append({"case":row["case"], "manual_actions":m, "automated_actions":a,
                        "difference_actions":m-a, "reduction_percent":100*(m-a)/m,
                        "measurement_pairs":int(row["measurement_pairs"]), "source":row["source"]})
    m = sum(row["manual_actions"] for row in results)
    a = sum(row["automated_actions"] for row in results)
    results.append({"case":"All four pairs", "manual_actions":m, "automated_actions":a,
                    "difference_actions":m-a, "reduction_percent":100*(m-a)/m,
                    "measurement_pairs":4, "source":"Sum of four case rows; percentage from totals"})
    write_csv(TABLES/"intervention_results.csv", results)
    result_md = markdown_table(["Case", "Manual actions", "Automated actions", "Difference", "Reduction"],
                 [[r["case"],r["manual_actions"],r["automated_actions"],r["difference_actions"],f'{r["reduction_percent"]:.2f}%'] for r in results])
    (TABLES/"intervention_results.md").write_text(result_md+"\n", encoding="utf-8")

    workloads = read_csv("workloads.csv")
    write_csv(TABLES/"workloads.csv", workloads)
    (TABLES/"workloads.md").write_text(markdown_table(
        ["Case", "Spatial dimensions", "Channels", "Sampling", "Sensitivities", "Operations"],
        [[r[k] for k in ["case","spatial_dimensions","channels","sampling_input","sensitivity_input","manual_operations"]] for r in workloads])+"\n",encoding="utf-8")

    verification = read_csv("verification.csv")
    write_csv(TABLES/"verification.csv", verification)
    (TABLES/"verification.md").write_text(markdown_table(
        ["Case", "Compared CFL outputs", "Reported cmp code", "Complex relative L2 to reference"],
        [[r["case"],r["compared_files"],r["reported_cmp_exit_code"],r["complex_relative_l2_to_reference"] or "Not evaluated"] for r in verification])+"\n",encoding="utf-8")

    actions = read_csv("action_breakdown.csv")
    total = {"action":"Total", "notes":"No other separate actions were reported"}
    for key in ["manual_each_original_case","manual_extended_case","automated_each_case"]:
        total[key] = sum(int(r[key]) for r in actions)
    actions.append(total)
    write_csv(TABLES/"action_breakdown.csv", actions)
    (TABLES/"action_breakdown.md").write_text(markdown_table(
        ["Action", "Manual per original case", "Manual extended case", "Automated per case"],
        [[r[k] for k in ["action","manual_each_original_case","manual_extended_case","automated_each_case"]] for r in actions])+"\n",encoding="utf-8")
    return results


def main():
    FIGURES.mkdir(exist_ok=True)
    TABLES.mkdir(exist_ok=True)
    available = {f.name for f in font_manager.fontManager.ttflist}
    font = "Times New Roman" if "Times New Roman" in available else "DejaVu Serif"
    plt.rcParams.update({"font.family":font,"font.size":11,"text.color":"#111111",
                         "axes.labelcolor":"#111111","xtick.color":"#111111",
                         "ytick.color":"#111111","pdf.fonttype":42,"ps.fonttype":42,
                         "hatch.linewidth":.6})
    counts = read_csv("intervention_counts.csv")
    results = build_tables(counts)
    runtime_workflow()
    intervention_bars(counts)
    metadata = {"source_repository_commit":COMMIT,"python_version":platform.python_version(),
                "matplotlib_version":matplotlib.__version__,"font_selected":font,
                "interpretation":"Regeneration of figures/tables from recorded summaries; no new experiment",
                "counts":results,"repeated_trial_uncertainty":"Not estimated; one pair per case; no error bars"}
    (HERE/"generation_metadata.json").write_text(json.dumps(metadata,indent=2)+"\n",encoding="utf-8")
    print("Regenerated two figures and four tables from recorded data.")
    print(f"Figure font: {font}")


if __name__ == "__main__":
    main()
