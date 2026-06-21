#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeRepaybillOrderRefundModel(AlipayModel):
    amount: Optional[str] = None
    bill_no: Optional[str] = None
    extend_params: Optional[str] = None
    memo: Optional[str] = None
    out_order_no: Optional[str] = None
    out_request_no: Optional[str] = None
