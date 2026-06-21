#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleAuctionBidInfoVO(AlipayModel):
    buyer_identify: Optional[str] = None
    buyer_name: Optional[str] = None
    buyer_price: Optional[str] = None
