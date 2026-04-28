"""
Module contains functions for saving LDF objects
"""
import os
import sys
import jinja2
import argparse
from typing import Union

from ldfparser.ldf import LDF
from ldfparser.parser import parse_ldf

def save_ldf(ldf: LDF,
             output_path: Union[str, bytes, os.PathLike],
             template_path: Union[str, bytes, os.PathLike] = None) -> None:
    """
    Saves as an LDF object as an `.ldf` file

    :param ldf: LDF object
    :type ldf: LDF
    :param output_path: Path where the file will be saved
    :type output_path: PathLike
    :param template_path: Path where the template is located, if not specified then an internal
                          template will be used
    :type template_path: PathLike
    """
    pass

def main():
    pass

if __name__ == '__main__':
    main()
