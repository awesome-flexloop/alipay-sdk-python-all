#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppBillRefundModel(AlipayModel):
    alipay_bill_no: Optional[str] = None
    extend_field: Optional[str] = None
    memo: Optional[str] = None
    out_order_no: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_from: Optional[str] = None
    scene: Optional[str] = None
