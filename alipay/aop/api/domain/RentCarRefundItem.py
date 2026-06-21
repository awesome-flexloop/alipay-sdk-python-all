#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentCarRefundItem(AlipayModel):
    bill_merchant_order_id: Optional[str] = None
    bill_refund_batch_no: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_result: Optional[str] = None
    trade_no: Optional[str] = None
