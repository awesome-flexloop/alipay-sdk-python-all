#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupPurchaseTimePeriod import GroupPurchaseTimePeriod
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupPurchaseBusinessTime(AlipayModel):
    days: Optional[str] = None
    open_24_hours: Optional[str] = None
    times: Optional[List[GroupPurchaseTimePeriod]] = None
