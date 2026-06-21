#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppFacepayBillPayModel(AlipayModel):
    bill_date: Optional[str] = None
    bill_key: Optional[str] = None
    biz_type: Optional[str] = None
    charge_inst: Optional[str] = None
    extend_field: Optional[str] = None
    fine_amount: Optional[str] = None
    inst_no: Optional[str] = None
    out_order_no: Optional[str] = None
    pay_amount: Optional[str] = None
    pid: Optional[str] = None
    sub_biz_type: Optional[str] = None
    user_identity_code: Optional[str] = None
