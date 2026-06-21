#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NexusPayPrice import NexusPayPrice
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubscriptionQueryPendingItem(AlipayModel):
    created: Optional[str] = None
    item_id: Optional[str] = None
    period_end: Optional[str] = None
    period_start: Optional[str] = None
    price: Optional[NexusPayPrice] = None
    quantity: Optional[str] = None
    status: Optional[str] = None
