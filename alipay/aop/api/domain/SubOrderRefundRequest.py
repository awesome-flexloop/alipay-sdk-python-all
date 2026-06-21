#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubOrderRefundRequest(AlipayModel):
    refund_amount: Optional[str] = None
    refund_applets_service_amount: Optional[str] = None
    refund_reason: Optional[str] = None
    sub_alipay_order_no: Optional[str] = None
