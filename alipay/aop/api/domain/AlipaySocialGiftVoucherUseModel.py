#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialGiftVoucherUseModel(AlipayModel):
    end_date: Optional[str] = None
    mid: Optional[str] = None
    order_id: Optional[str] = None
    price: Optional[str] = None
    start_date: Optional[str] = None
    use_price: Optional[str] = None
    voucher_id: Optional[str] = None
