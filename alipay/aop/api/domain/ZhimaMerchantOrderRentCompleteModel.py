#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantOrderRentCompleteModel(AlipayModel):
    extend_info: Optional[str] = None
    order_no: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_amount_type: Optional[str] = None
    product_code: Optional[str] = None
    restore_shop_name: Optional[str] = None
    restore_time: Optional[str] = None
