#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PlateInfoForYiCai(AlipayModel):
    category: Optional[str] = None
    id: Optional[str] = None
    plate_name: Optional[str] = None
    symbol_name: Optional[str] = None
