#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentRoyaltyEarlyBuyModel(AlipayModel):
    execute_scene: Optional[str] = None
    invest_id: Optional[str] = None
    operator: Optional[str] = None
    order_list: Optional[str] = None
    seller_id: Optional[str] = None
