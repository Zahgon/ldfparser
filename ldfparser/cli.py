"""Command Line Interface
"""
import argparse
import json
import os
import sys

from ldfparser import LDF, LinFrame, LinMaster, LinSignal, LinSlave, parse_ldf

def auto_int(number: str):
    """Converts a string to integer"""
    pass

def exit_with_error(code: int, message: str):
    """Exits with the given exit code and message"""
    pass

def parse_args(args):
    pass

def main():
    pass

def handle_node_subcommand(args, ldf: LDF):
    pass

def handle_frame_subcommand(args, ldf: LDF):
    pass

def handle_signal_subcommand(args, ldf: LDF):
    pass

def export_ldf(ldf: LDF, output: str = None):
    pass

def print_ldf_info(ldf: LDF, extended: bool = False):
    pass

def print_slave_info(slave: LinSlave):
    pass

def print_master_info(master: LinMaster):
    pass

def print_frame_info(frame: LinFrame):
    pass

def print_signal_info(signal: LinSignal):
    pass
