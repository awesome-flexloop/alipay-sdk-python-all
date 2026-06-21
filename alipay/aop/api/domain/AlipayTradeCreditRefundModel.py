#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeCreditRefundModel(AlipayModel):
    credit_biz_order_id: Optional[str] = None
    out_request_no: Optional[str] = None
    refund_amount: Optional[str] = None
