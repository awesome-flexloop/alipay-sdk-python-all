#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RepayTradeDetail import RepayTradeDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeRepaybillCreateModel(AlipayModel):
    bill_amount: Optional[str] = None
    bill_product: Optional[str] = None
    out_bill_no: Optional[str] = None
    repay_expire_date: Optional[str] = None
    repay_trade_details: Optional[List[RepayTradeDetail]] = None
    user_id: Optional[str] = None
