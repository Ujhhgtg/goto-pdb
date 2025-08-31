#!/usr/bin/env python
# -*- coding: utf-8 -*-

import inspect
import io
import sys


def get_upper_stack_lineno(levels: int = 1) -> int:
    stack = inspect.stack()
    upper_stack = stack[levels]
    return upper_stack.lineno


def goto(lineno_delta: int) -> None:
    target = get_upper_stack_lineno(2) + lineno_delta
    stdout = sys.stdout
    sys.stdout = io.StringIO()
    breakpoint(commands=["n", "n", "n", f"j {target}", "c"])
    sys.stdout = stdout
