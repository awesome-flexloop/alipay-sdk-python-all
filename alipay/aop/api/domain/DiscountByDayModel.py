#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiscountByDayModel(AlipayModel):
    begin_day: Optional[str] = None
    discount: Optional[str] = None
    end_day: Optional[str] = None
