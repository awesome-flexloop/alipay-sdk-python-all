#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DiscountRateModel import DiscountRateModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StagedDiscountDstCampPrizeModel(AlipayModel):
    budget_id: Optional[str] = None
    discount_rate_model_list: Optional[List[DiscountRateModel]] = None
    id: Optional[str] = None
    max_discount_amt: Optional[str] = None
