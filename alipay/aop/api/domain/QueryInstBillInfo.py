#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.QueryInstBillDetail import QueryInstBillDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryInstBillInfo(AlipayModel):
    amount: Optional[str] = None
    balance: Optional[str] = None
    bill_date: Optional[str] = None
    bill_detail: Optional[List[QueryInstBillDetail]] = None
    bill_fines: Optional[str] = None
    bill_key: Optional[str] = None
    bill_user_name: Optional[str] = None
    charge_inst: Optional[str] = None
    charge_uniq_id: Optional[str] = None
    chargeoff_inst: Optional[str] = None
    company_id: Optional[str] = None
    extend: Optional[str] = None
    order_type: Optional[str] = None
    out_id: Optional[str] = None
    return_message: Optional[str] = None
    sub_order_type: Optional[str] = None
