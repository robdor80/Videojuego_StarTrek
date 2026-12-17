"""Compatibility entry point for actual Tk layout acceptance."""
import argparse
from pathlib import Path
from test_aster_ux_gui import layout

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--runner', type=Path, required=True)
    parser.add_argument('--without-art', action='store_true',
                        help='Check layout and radar behavior while the artwork gate is pending')
    args = parser.parse_args()
    layout(args.runner.resolve(), require_art=not args.without_art)
