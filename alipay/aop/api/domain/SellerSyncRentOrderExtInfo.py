#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SellerSyncRentOrderExtInfo(AlipayModel):
    order_sign_price: Optional[str] = None
    order_type: Optional[str] = None
    rent_end_time: Optional[str] = None
    rent_mode: Optional[str] = None
    rent_start_time: Optional[str] = None
