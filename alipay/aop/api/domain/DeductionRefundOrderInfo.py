#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeductionRefundOrderInfo(AlipayModel):
    biz_time: Optional[str] = None
    out_order_no: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_cash: Optional[str] = None
    refund_order_id: Optional[str] = None
    refund_status: Optional[str] = None
