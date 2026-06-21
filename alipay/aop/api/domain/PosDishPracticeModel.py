#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosDishPracticeModel(AlipayModel):
    increase_mode: Optional[str] = None
    increase_price: Optional[str] = None
    practice_id: Optional[str] = None
    practice_name: Optional[str] = None
    sort: Optional[str] = None
