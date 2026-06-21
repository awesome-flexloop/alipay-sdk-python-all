#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CardEachPromoInfo import CardEachPromoInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardPromoInfo(AlipayModel):
    each_promo_list: Optional[List[CardEachPromoInfo]] = None
    funding_model: Optional[str] = None
    total_promo_price: Optional[str] = None
