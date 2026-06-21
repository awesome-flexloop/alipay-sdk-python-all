#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TradeFundBillDetail(AlipayModel):
    amount: Optional[str] = None
    asset_type_code: Optional[str] = None
    asset_user_id: Optional[str] = None
    asset_user_open_id: Optional[str] = None
    biz_pay_type: Optional[str] = None
    create_time: Optional[str] = None
    payment_no: Optional[str] = None
