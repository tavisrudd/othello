#!/bin/bash
exec uv run --no-project --with numpy --with scipy --with sympy --with mpmath python "$@"
