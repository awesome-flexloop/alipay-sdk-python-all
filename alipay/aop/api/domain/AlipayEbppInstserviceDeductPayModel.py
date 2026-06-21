#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInstserviceDeductPayModel(AlipayModel):
    agreement_id: Optional[str] = None
    bill_date: Optional[str] = None
    bill_key: Optional[str] = None
    ededuct_product_code: Optional[str] = None
    extend_field: Optional[str] = None
    fine_amount: Optional[str] = None
    inst_id: Optional[str] = None
    open_id: Optional[str] = None
    out_order_no: Optional[str] = None
    pay_amount: Optional[str] = None
    pid: Optional[str] = None
    user_id: Optional[str] = None
