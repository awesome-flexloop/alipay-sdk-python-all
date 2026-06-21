#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubscriptionItem import SubscriptionItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeSubscriptionCreateModel(AlipayModel):
    customer_id: Optional[str] = None
    items: Optional[List[SubscriptionItem]] = None
    metadata: Optional[str] = None
    pay_amount: Optional[str] = None
    subscribe_title: Optional[str] = None
    trial_desc: Optional[str] = None
    trial_period_days: Optional[str] = None
