#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitOrderInfo import BenefitOrderInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitLuckDrawInfo(AlipayModel):
    can_luck_draw: Optional[str] = None
    has_luck_draw: Optional[str] = None
    order_info: Optional[BenefitOrderInfo] = None
