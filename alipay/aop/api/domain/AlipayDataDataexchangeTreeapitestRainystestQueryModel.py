#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataexchangeTreeapitestRainystestQueryModel(AlipayModel):
    demo: Optional[str] = None
    demo_choice: Optional[str] = None
    demo_sp: Optional[str] = None
