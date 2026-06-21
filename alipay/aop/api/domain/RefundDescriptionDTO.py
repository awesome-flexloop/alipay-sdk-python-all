#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundDescriptionDTO(AlipayModel):
    buyer_amount: Optional[str] = None
    fail_code: Optional[str] = None
    kb_order_discount: Optional[str] = None
    online_payment_no: Optional[str] = None
    payable_amount: Optional[str] = None
    payment_id: Optional[str] = None
    payment_method: Optional[str] = None
    refund_status: Optional[str] = None
    seller_amount: Optional[str] = None
