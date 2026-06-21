#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishPracticeInfo(AlipayModel):
    dish_id: Optional[str] = None
    increase_mode: Optional[str] = None
    increase_price: Optional[str] = None
    practice_name: Optional[str] = None
