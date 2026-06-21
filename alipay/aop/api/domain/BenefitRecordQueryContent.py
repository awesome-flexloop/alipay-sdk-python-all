#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BenefitOrderInfo import BenefitOrderInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitRecordQueryContent(AlipayModel):
    play_luck_draw_order_infos: Optional[List[BenefitOrderInfo]] = None
