#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeIndustryTradeRefundModel(AlipayModel):
    amount: Optional[str] = None
    ext_info: Optional[str] = None
    memo: Optional[str] = None
    out_fund_no: Optional[str] = None
    out_refund_no: Optional[str] = None
    product_code: Optional[str] = None
    zm_order_id: Optional[str] = None
