#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShopTimePeriod import ShopTimePeriod
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AShopBusinessTime(AlipayModel):
    days: Optional[str] = None
    open_24_hours: Optional[str] = None
    times: Optional[List[ShopTimePeriod]] = None
