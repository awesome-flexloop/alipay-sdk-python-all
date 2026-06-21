#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenServicemarketOrderRejectModel(AlipayModel):
    commodity_order_id: Optional[str] = None
    reject_reason: Optional[str] = None
