#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccountRecord(AlipayModel):
    alipay_order_no: Optional[str] = None
    balance: Optional[str] = None
    business_type: Optional[str] = None
    create_time: Optional[str] = None
    in_amount: Optional[str] = None
    memo: Optional[str] = None
    merchant_order_no: Optional[str] = None
    opt_user_id: Optional[str] = None
    out_amount: Optional[str] = None
    self_user_id: Optional[str] = None
    type: Optional[str] = None
