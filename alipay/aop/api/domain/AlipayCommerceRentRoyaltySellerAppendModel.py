#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentRoyaltySellerAppendModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    execute_scene: Optional[str] = None
    order_id: Optional[str] = None
    period: Optional[str] = None
    royalty_type: Optional[str] = None
    stage: Optional[str] = None
