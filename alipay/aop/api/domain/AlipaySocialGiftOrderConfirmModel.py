#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialGiftOrderConfirmModel(AlipayModel):
    end_date: Optional[str] = None
    mid: Optional[str] = None
    order_id: Optional[str] = None
    start_date: Optional[str] = None
    total_price: Optional[str] = None
