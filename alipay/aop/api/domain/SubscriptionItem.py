#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubscriptionItem(AlipayModel):
    coupon_id: Optional[str] = None
    item_id: Optional[str] = None
    price_id: Optional[str] = None
    quantity: Optional[str] = None
    source_quantity: Optional[str] = None
    target_quantity: Optional[str] = None
