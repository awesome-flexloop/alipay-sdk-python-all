#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FinSymbolDetail(AlipayModel):
    symbol_code: Optional[str] = None
    symbol_name: Optional[str] = None
