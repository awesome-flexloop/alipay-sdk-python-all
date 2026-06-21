#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WaitRepaymentOrderInfo(AlipayModel):
    advance_order_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    biz_product: Optional[str] = None
    open_id: Optional[str] = None
    orig_biz_order_id: Optional[str] = None
    wait_repayment_amount: Optional[str] = None
