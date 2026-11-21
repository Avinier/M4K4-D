"""Inspection subset of the integral frame; not a separate printable component."""
from build123d import Color
import d107_umbilical as U


def gen_step():
    cradle = U.pcb08_cradle()
    cradle.label = "PCB08_cradle_integral_frame_subset_DO_NOT_PRINT_SEPARATELY"
    cradle.color = Color(0.72, 0.74, 0.77)
    return cradle
