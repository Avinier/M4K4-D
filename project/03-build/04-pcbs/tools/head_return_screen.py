"""Assumption-labelled R7 DC sharing screen; not a release qualification."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    cases = []
    for contact in (0.005, 0.010):
        for reference_length in (0.05, 0.10, 0.15):
            head = 0.35 * 0.053 + 2 * contact
            c2 = display = 0.35 * 0.134 + 2 * contact
            signal = 0.35 * 0.213 + 2 * contact
            logic = 1 / (1 / c2 + 1 / display + 1 / signal)
            reference = reference_length * 0.213 + 2 * contact
            for r7 in (0, 10):
                current = 2.4 * head / (head + reference + r7 + logic)
                cases.append(dict(contact_ohm=contact, reference_length_m=reference_length,
                                  r7_ohm=r7, reference_current_A=current,
                                  r7_drop_V=current*r7, r7_loss_W=current**2*r7))
    result = dict(status="SENSITIVITY_ONLY_NOT_QUALIFIED", cases=cases,
                  assumptions="350 mm W47 conductors; copper at 20 C; two assumed contacts per path; R1/R10 zero ohms; local reference branch 50–150 mm.",
                  omitted="W24/yaw and other external parallel returns, actual crimp/contact resistance, thermal rise, dynamic bus behaviour.",
                  release="Measure actual branch lengths, J2.1 current and bus levels before selecting R7 population.")
    out = HERE.parent / "head-return-screen.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    for r7 in (0, 10):
        values = [c["reference_current_A"] for c in cases if c["r7_ohm"] == r7]
        print(f"R7 {r7} ohm: {min(values):.4f}–{max(values):.4f} A (assumptions only)")


if __name__ == "__main__":
    main()
