#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NexusPayPrice import NexusPayPrice
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubscriptionQueryItem(AlipayModel):
    coupon_id: Optional[str] = None
    created: Optional[str] = None
    discount_amount: Optional[str] = None
    item_id: Optional[str] = None
    price: Optional[NexusPayPrice] = None
    quantity: Optional[str] = None
