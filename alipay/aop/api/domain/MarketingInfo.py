#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PromotionDetail import PromotionDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MarketingInfo(AlipayModel):
    promotion_list: Optional[List[PromotionDetail]] = None
    total_amount: Optional[str] = None
    use_mode: Optional[str] = None
