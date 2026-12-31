"""D-109 Level 3: body-harness route reserves (world boxes x0, x1, y0, y1, z0, z1).

Same method as D106_ROUTES: a box round each bundle with bend room; each chain
is a list of boxes whose neighbours overlap, from one endpoint
(body_harness_endpoints) to another. "D106:<name>" reuses a chassis box.
Checked by check_d109_routes.py. All `E`.
"""

ROUTES = {
    # T1 rear bay (W03r, W05c, W05b): polylines straight to the power switch since D-158 (d158-routes.json)
    # T2 tray feed: W11, W12, W14 from M5's own holes
    "T2_M5_TO_S5": (-19.0, 6.0, -46.0, -35.4, 74.5, 80.0),
    "T2_W10_FROM_M4": (4.1, 10.0, -3.3, 21.7, 72.0, 84.4),
    "T2_W10_TO_DROP": (-3.0, 10.0, -46.0, -39.0, 80.5, 84.4),
    "T2_W10_TRAY_DROP": (-3.0, 3.0, -46.0, -39.0, 77.0, 92.2),        # the old Pi pigtail passage through the tray
    # T3 -Y riser: W13, W14, W17 (behind the tray's rear edge, X -35.5)
    "T3_JS18_AFT": (-45.0, -12.0, -46.0, -38.0, 70.0, 75.0),
    "T3_S5_TO_RISER": (-45.0, -18.0, -46.0, -38.0, 74.5, 80.0),
    "T3_RISER": (-45.0, -40.0, -46.0, -38.0, 70.0, 117.5),         # shell above Z 117.8
    "T3_TO_NECK_PLUGS": (-45.0, -17.9, -41.0, -26.0, 114.0, 118.5),   # D-157: to the two neck plugs on the shelf card
    "T3_TO_YAW_SPLICES": (-45.0, 8.5, -45.4, -42.9, 115.0, 117.5),     # D-157: to the yaw servo's splices
    # T5 audio: W27 x4, W28, W12 (W26 from the Pi's pins is a D-157 polyline)
    # W27 free tails (F2 fix): the leads are dressed on the shell skin (study_d109_mic_leads.py)
    # to exits in the open front; only these tails move relative to the shell. Each box admits
    # the 2x3 plug section (5.6 x 8.1, E) across its travel.
    "T5_TAIL_IN_PY": (74.5, 80.1, 58.0, 74.0, 100.0, 110.0),        # from the +Y skin exits inboard, low
    "T5_TAIL_IN_NY": (74.5, 80.1, -74.0, -58.0, 100.0, 110.0),
    "T5_TAIL_UP_NY": (74.5, 80.1, -64.5, -56.0, 100.0, 132.0),       # inside the narrowing skin; 8.5 wide for the plug
    "T5_TAIL_CROSS_HIGH": (74.5, 80.1, -64.5, 62.0, 123.5, 132.0),   # over the Pi/PCB-09 (X 78) and the amp terminal (Z 121.4); shell front wall at X 80.2
    "T5_TAIL_UP": (74.5, 80.1, 53.2, 62.0, 106.0, 132.0),           # +Y of the amp terminal (Y 53)
    "T5_TAIL_OVER_HUB": (53.6, 80.1, 41.0, 58.5, 123.5, 132.0),     # over the hub bracket and amp; frame lip at X < 53.5
    "T5_TAIL_OVER_PINS": (40.6, 62.0, 41.0, 58.5, 118.6, 126.0),     # D-158: over the upper jumper sockets
    "T5_TAIL_AT_PINS": (40.6, 46.6, 41.0, 58.5, 101.0, 123.4),      # down behind them, sockets pushed on toward +X
    # W28 stays -X of the speaker acoustic cavity keep-out (X >= 82) except at its two ends
    # (2026-11-17: the old boxes ran the lead 2 mm inside the cavity along its whole length).
    "T5_W28_A": (79.9, 81.4, 34.0, 53.0, 104.0, 119.0),
    "T5_W28_B": (78.0, 80.5, 1.0, 36.0, 100.0, 106.0),
    "T5_W28_C": (80.0, 82.0, -1.5, 1.5, 98.0, 101.0),               # last 2 mm to the speaker tabs
    "T5_W12_CROSS": (5.5, 10.0, -46.0, 30.0, 78.0, 84.4),            # under the tray to beyond its +Y edge (23.5)
    "T5_W12_UNDER_PY": (4.0, 32.0, 24.0, 30.0, 78.0, 84.4),          # under the yaw servo (Z 84.6)
    "T5_W12_PY_RISE": (27.0, 32.0, 23.6, 32.0, 78.0, 100.0),          # +X of the yaw servo
    "T5_W12_PY_FWD": (27.0, 72.0, 26.0, 32.0, 95.0, 100.0),          # under PCB-09 (Z 106.4)
    "T5_W12_JOG": (70.0, 80.5, 26.0, 38.5, 95.0, 103.0),
    "T5_W12_TO_AMP": (72.3, 80.5, 38.0, 46.0, 99.5, 103.0),          # over the fuse holder (Z 99)
    "T5_W12_AMP_PINS": (71.6, 72.3, 42.7, 46.0, 100.0, 103.0),
    # T6 rear panel and control: W40; mushroom keep-out is X -50..-26, Y +-11, Z 94.5-116.5
    # W40 switch: off the NO terminals +X out of the mushroom keep-out (X -26.1), back along Y -12.3
    # outside the keep-out (|Y| 11), down to the power switch's own A/B button pads (D-157: no buffer).
    "T6_SW_EXIT": (-28.7, -24.2, -1.5, 1.5, 104.5, 107.5),
    "T6_SW_SIDE": (-25.8, -24.2, -13.2, 1.5, 105.5, 107.5),
    "T6_SW_BACK": (-38.4, -24.2, -13.2, -11.4, 105.5, 107.5),
    "T6_SW_DOWN": (-38.4, -36.2, -13.2, -11.4, 92.0, 107.5),
    "T6_SW_TO_M1": (-42.2, -36.2, -13.6, -11.4, 91.6, 94.0),
}

# chain: (start endpoint, [boxes], end endpoint)
CHAINS = {
    "W10": ("M4", ["T2_W10_FROM_M4", "T5_W12_CROSS", "T2_W10_TO_DROP", "T2_W10_TRAY_DROP"], "PI_USBC"),
    "W11": ("M5_PADS", ["T2_M5_TO_S5"], "SS34"),
    "W14": ("M5_PADS", ["T2_M5_TO_S5", "T3_S5_TO_RISER", "T3_RISER", "T3_TO_NECK_PLUGS"], "NECK_DISPLAY"),
    "W13": ("J_S18_H_BODY", ["D106:JS18_BODY_LEADS", "T3_JS18_AFT", "T3_RISER", "T3_TO_NECK_PLUGS"], "NECK_SERVO"),
    "W17": ("J_S18_Y_BODY", ["D106:JS18_BODY_LEADS", "T3_JS18_AFT", "T3_RISER", "T3_TO_YAW_SPLICES"], "YAW_SPLICES"),
    "W40 switch": ("MUSHROOM", ["T6_SW_EXIT", "T6_SW_SIDE", "T6_SW_BACK", "T6_SW_DOWN", "T6_SW_TO_M1"], "M1"),
    "W27 FL": ("HUB_MIC_HEADERS", ["T5_TAIL_AT_PINS", "T5_TAIL_OVER_PINS", "T5_TAIL_OVER_HUB", "T5_TAIL_UP", "T5_TAIL_IN_PY"], "SKIN_EXIT_FRONT_L"),
    "W27 FR": ("HUB_MIC_HEADERS", ["T5_TAIL_AT_PINS", "T5_TAIL_OVER_PINS", "T5_TAIL_OVER_HUB", "T5_TAIL_CROSS_HIGH", "T5_TAIL_UP_NY", "T5_TAIL_IN_NY"], "SKIN_EXIT_FRONT_R"),
    "W27 RL": ("HUB_MIC_HEADERS", ["T5_TAIL_AT_PINS", "T5_TAIL_OVER_PINS", "T5_TAIL_OVER_HUB", "T5_TAIL_UP", "T5_TAIL_IN_PY"], "SKIN_EXIT_REAR_L"),
    "W27 RR": ("HUB_MIC_HEADERS", ["T5_TAIL_AT_PINS", "T5_TAIL_OVER_PINS", "T5_TAIL_OVER_HUB", "T5_TAIL_CROSS_HIGH", "T5_TAIL_UP_NY", "T5_TAIL_IN_NY"], "SKIN_EXIT_REAR_R"),
    "W28": ("AMP_TERMINAL", ["T5_W28_A", "T5_W28_B", "T5_W28_C"], "SPEAKER"),
    "W12": ("M5_PADS", ["T2_M5_TO_S5", "T5_W12_CROSS", "T5_W12_UNDER_PY", "T5_W12_PY_RISE", "T5_W12_PY_FWD",
                              "T5_W12_JOG", "T5_W12_TO_AMP", "T5_W12_AMP_PINS"], "AMP"),
}


# Route boxes that must enter a keep-out to reach their endpoint's terminals (checked by
# check_d109_routes; the visible wire is held to the endpoint zone by check_body_harness).
KEEPOUT_ENTRY = {"T6_SW_EXIT": "POWER_BUTTON_MUSHROOM_BEHIND_PANEL_KEEP_OUT"}   # NO screw terminals sit inside it


def box(entry, name):
    return entry.D106_ROUTES[name[5:]] if name.startswith("D106:") else ROUTES[name]
