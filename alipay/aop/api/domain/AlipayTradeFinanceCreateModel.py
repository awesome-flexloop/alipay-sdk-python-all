#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeFinanceCreateModel(AlipayModel):
    amount: Optional[str] = None
    biz_date: Optional[str] = None
    business_params: Optional[str] = None
    out_order_no: Optional[str] = None
    out_request_no: Optional[str] = None
    settlement_no: Optional[str] = None
