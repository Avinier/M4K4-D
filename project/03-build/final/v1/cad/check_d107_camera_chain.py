"""D-107 camera harness qualification gaps missed by clearance checks.

Run with the legacy CAD Python from this directory. Five nominal geometry
screens are distinct from received-connector, strain-relief and electrical
validation of the flat ribbon link (D-158).
"""

import json
import math
from pathlib import Path

from build123d import Compound, export_step
import d107_umbilical as U
import head_harness as H


def route_length(points):
    return sum(math.dist(a, b) for a, b in zip(points, points[1:]))


def main():
    head_plug = U.camera_parts(U.HEAD_BOARD)['HDMI_RIBBON_PLUG_E'].bounding_box()
    body_plug = U.camera_parts(U.BODY_BOARD)['HDMI_RIBBON_PLUG_E'].bounding_box()
    head_before, head_end = U.RIBBON_HEAD[-2:]
    body_start, body_after = U.RIBBON_BODY[0][:2]
    head_route = route_length(H.HEAD_FFC_POINTS)
    body_route = route_length(H.BODY_FFC_POINTS)
    body_undressed = H.BODY_FFC_LENGTH - body_route - H.FFC_INSERTION_ALLOWANCE - H.FFC_SERVICE_ALLOWANCE

    checks = [
        {
            'name': 'head_ribbon_enters_plug_from_its_rear',
            'pass': head_before[1] < head_plug.min.Y and abs(head_end[1] - head_plug.min.Y) < 0.2
                    and head_plug.min.Z <= head_end[2] <= head_plug.max.Z,
            'head_plug_rear_y_mm': head_plug.min.Y,
            'last_two_xyz_mm': [head_before, head_end],
            'finding': 'The ribbon must come up behind the plug (-Y) and enter it along +Y.',
        },
        {
            'name': 'body_ribbon_leaves_plug_rear',
            'pass': abs(body_start[1] - body_plug.max.Y) < 0.2 and body_after[1] > body_start[1],
            'body_plug_rear_y_mm': body_plug.max.Y,
            'first_two_xyz_mm': [body_start, body_after],
            'finding': 'The ribbon must leave the plug along +Y.',
        },
        {
            'name': 'head_15way_envelope_is_one_continuous_part',
            'pass': len(H.head_ffc()) == 1,
            'separate_solid_count': len(H.head_ffc()),
            'finding': 'A continuous ribbon solid is required through all bends.',
        },
        {
            'name': 'body_150mm_ribbon_excess_is_dressed_in_model',
            'pass': body_undressed <= 5.0,
            'modeled_centerline_mm': body_route,
            'purchased_length_mm': H.BODY_FFC_LENGTH,
            'insertion_and_service_allowance_mm': H.FFC_INSERTION_ALLOWANCE + H.FFC_SERVICE_ALLOWANCE,
            'undressed_excess_mm': body_undressed,
            'finding': 'The 150 mm stock length must fit its fold and insertion allowance.',
        },
        {
            'name': 'head_150mm_ribbon_length_reaches_nominal_route',
            'pass': H.HEAD_FFC_LENGTH >= head_route + H.FFC_INSERTION_ALLOWANCE + H.FFC_SERVICE_ALLOWANCE,
            'modeled_centerline_mm': head_route,
            'stock_length_mm': H.HEAD_FFC_LENGTH,
            'reserve_after_allowances_mm': H.HEAD_FFC_LENGTH - head_route - H.FFC_INSERTION_ALLOWANCE - H.FFC_SERVICE_ALLOWANCE,
        },
    ]
    report = {
        'qualified': all(item['pass'] for item in checks),
        'passed': sum(item['pass'] for item in checks),
        'total': len(checks),
        'checks': checks,
        'physical_gates': [
            'Received B0091 connector positions/contact faces and board retention',
            'Desk test: picture through both adapter boards, both ribbon plugs and the 500 mm ribbon',
            'Camera stream while the ribbon is twisted 60 degrees each way by hand, then at all head poses',
            'Received 15-way and 15-to-22 ribbon fold, contact polarity and slack dress',
        ],
    }
    focus = []
    for name, shape in U.camera_parts(U.HEAD_BOARD).items():
        shape.label = 'B0091_HEAD_' + name
        focus.append(shape)
    lead = U.strip(U.RIBBON_HEAD, [(1, 0, 0)] * (len(U.RIBBON_HEAD) - 1))
    lead.label = 'W47_CAMERA_RIBBON_HEAD_RUN'
    focus.append(lead)
    for i, shape in enumerate(H.head_ffc(), 1):
        shape.label = f'HEAD_FFC_SEGMENT_{i}'
        focus.append(shape)
    export_step(Compound(label='D107 head camera audit', children=focus), 'd107-head-camera-audit.step')
    Path('check_d107_camera_chain-report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(f"check_d107_camera_chain: {report['passed']}/{report['total']} pass; qualified={report['qualified']}")
    for item in checks:
        if not item['pass']:
            print('FAIL', item['name'], '-', item['finding'])
    raise SystemExit(0 if report['qualified'] else 1)


if __name__ == '__main__':
    main()
