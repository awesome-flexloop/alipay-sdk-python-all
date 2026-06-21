#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderInvoiceItem(AlipayModel):
    favoured_policy_flag: Optional[str] = None
    invoice_line_property: Optional[str] = None
    item_amount: Optional[str] = None
    item_category_name: Optional[str] = None
    item_name: Optional[str] = None
    item_num: Optional[str] = None
    item_spec: Optional[str] = None
    item_tax_amount: Optional[str] = None
    item_tax_code: Optional[str] = None
    item_tax_rate: Optional[str] = None
    item_total_amount: Optional[str] = None
    item_unit: Optional[str] = None
    item_unit_amount: Optional[str] = None
    related_blue_serial_no: Optional[str] = None
    serial_no: Optional[str] = None
