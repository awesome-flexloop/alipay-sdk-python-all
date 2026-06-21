#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StockShippingStepInfo(AlipayModel):
    event_address: Optional[str] = None
    event_time: Optional[str] = None
    ext_info: Optional[str] = None
    status: Optional[str] = None
