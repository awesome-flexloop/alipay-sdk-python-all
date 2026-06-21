#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubscriptionQueryItem import SubscriptionQueryItem
from alipay.aop.api.domain.SubscriptionQueryPendingItem import SubscriptionQueryPendingItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Subscription(AlipayModel):
    cancel_at_period_end: Optional[str] = None
    canceled_date: Optional[str] = None
    created: Optional[str] = None
    current_period_end: Optional[str] = None
    current_period_start: Optional[str] = None
    customer_id: Optional[str] = None
    items: Optional[List[SubscriptionQueryItem]] = None
    metadata: Optional[str] = None
    pending_items: Optional[List[SubscriptionQueryPendingItem]] = None
    start_date: Optional[str] = None
    subscribe_title: Optional[str] = None
    subscription_id: Optional[str] = None
    subscription_status: Optional[str] = None
    trial_end: Optional[str] = None
    trial_start: Optional[str] = None
