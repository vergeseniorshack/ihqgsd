# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Compatibility shim for the pre-v0.1 backtester import path.

New code should import :class:`algoquant.Backtester`.
"""

from algoquant.backtester import Backtester

__all__ = ["Backtester"]
