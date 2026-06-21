#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeFinancePrecreateModel(AlipayModel):
    alipay_account: Optional[str] = None
    alipay_account_type: Optional[str] = None
    amount: Optional[str] = None
    biz_date: Optional[str] = None
    ext_info: Optional[str] = None
    out_order_no: Optional[str] = None
    out_request_no: Optional[str] = None
