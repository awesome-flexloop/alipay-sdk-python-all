#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndirectIsvTerminalInfo(AlipayModel):
    terminal_brand: Optional[str] = None
    terminal_id: Optional[str] = None
