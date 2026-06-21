#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitLuckDrawInfo import BenefitLuckDrawInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitActionContent(AlipayModel):
    luck_draw_info: Optional[BenefitLuckDrawInfo] = None
