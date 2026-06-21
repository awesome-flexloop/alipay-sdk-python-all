#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubOrderInfo(AlipayModel):
    bill_date: Optional[str] = None
    billkey: Optional[str] = None
    charge_inst: Optional[str] = None
    pay_amount: Optional[str] = None
    status: Optional[str] = None
    sub_biz_type: Optional[str] = None
    sub_order_no: Optional[str] = None
