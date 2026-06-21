#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceItemApplyOpenModel(AlipayModel):
    item_ex_tax_amount: Optional[str] = None
    item_name: Optional[str] = None
    item_no: Optional[str] = None
    item_quantity: Optional[str] = None
    item_spec: Optional[str] = None
    item_sum_amount: Optional[str] = None
    item_tax_amount: Optional[str] = None
    item_tax_rate: Optional[str] = None
    item_unit: Optional[str] = None
    item_unit_price: Optional[str] = None
    prefer_policy_flag: Optional[str] = None
    row_type: Optional[str] = None
    special_manage_flag: Optional[str] = None
    zero_tax_flag: Optional[str] = None
