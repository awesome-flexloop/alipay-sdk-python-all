#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CategoryRangeInfo(AlipayModel):
    high: Optional[str] = None
    low: Optional[str] = None
