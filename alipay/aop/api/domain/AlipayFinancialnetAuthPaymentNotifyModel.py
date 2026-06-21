#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthPaymentNotifyModel(AlipayModel):
    basic_amount: Optional[str] = None
    benefit_amount: Optional[str] = None
    biz_status: Optional[str] = None
    commodity_type: Optional[str] = None
    open_id: Optional[str] = None
    out_commodity_id: Optional[str] = None
    out_order_no: Optional[str] = None
    platform_id: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
    validate_token: Optional[str] = None
