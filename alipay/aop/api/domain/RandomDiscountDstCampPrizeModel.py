#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DiscountRandomModel import DiscountRandomModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RandomDiscountDstCampPrizeModel(AlipayModel):
    budget_id: Optional[str] = None
    discount_random_model_list: Optional[List[DiscountRandomModel]] = None
    id: Optional[str] = None
    max_random_discount_rate: Optional[str] = None
