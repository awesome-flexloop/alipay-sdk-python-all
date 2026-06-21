#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantOrderRentModifyModel(AlipayModel):
    borrow_time: Optional[str] = None
    expiry_time: Optional[str] = None
    order_no: Optional[str] = None
    product_code: Optional[str] = None
