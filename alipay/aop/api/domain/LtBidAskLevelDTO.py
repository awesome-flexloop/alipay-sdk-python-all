#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LtOrderDTO import LtOrderDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LtBidAskLevelDTO(AlipayModel):
    big_order_percent: Optional[str] = None
    orders: Optional[List[LtOrderDTO]] = None
    price: Optional[str] = None
    seat_count: Optional[str] = None
    volume: Optional[str] = None
