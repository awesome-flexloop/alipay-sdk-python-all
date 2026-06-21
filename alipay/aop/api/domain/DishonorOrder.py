#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DishonorOrder(AlipayModel):
    amount: Optional[str] = None
    dishonor_date: Optional[str] = None
    fail_reason: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    pay_date: Optional[str] = None
    payer_account: Optional[str] = None
    payment_no: Optional[str] = None
