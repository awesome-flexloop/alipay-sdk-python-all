#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndustryInvoiceItemInfo(AlipayModel):
    favoured_policy_flag: Optional[str] = None
    invoice_amount: Optional[str] = None
    invoice_line_property: Optional[str] = None
    item_amount: Optional[str] = None
    item_amount_without_tax: Optional[str] = None
    item_code: Optional[str] = None
    item_name: Optional[str] = None
    item_num: Optional[str] = None
    item_spec: Optional[str] = None
    item_tax_amount: Optional[str] = None
    item_tax_rate: Optional[str] = None
    item_unit: Optional[str] = None
    item_unit_amount: Optional[str] = None
    related_blue_serial_no: Optional[str] = None
    serial_no: Optional[str] = None
    tax_code: Optional[str] = None
