#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundCouponWufuCostassetsQueryModel(AlipayModel):
    cost_count: Optional[str] = None
    cost_merchant_card: Optional[str] = None
    ext_info: Optional[str] = None
    open_id: Optional[str] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
