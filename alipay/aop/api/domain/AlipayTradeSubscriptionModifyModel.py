#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubscriptionItem import SubscriptionItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeSubscriptionModifyModel(AlipayModel):
    cancel_at_period_end: Optional[str] = None
    description: Optional[str] = None
    items: Optional[List[SubscriptionItem]] = None
    modify_type: Optional[str] = None
    pay_amount: Optional[str] = None
    preserve_billing_cycle: Optional[str] = None
    subscribe_title: Optional[str] = None
    subscription_id: Optional[str] = None
