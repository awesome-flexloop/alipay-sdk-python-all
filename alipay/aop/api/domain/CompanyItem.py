#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompanyItem(AlipayModel):
    company_item_id: Optional[str] = None
    favoured_policy_flag: Optional[str] = None
    item_category_name: Optional[str] = None
    item_name: Optional[str] = None
    item_spec: Optional[str] = None
    item_tax_rate: Optional[str] = None
    item_unit: Optional[str] = None
    item_unit_amount_with_tax: Optional[str] = None
    out_item_id: Optional[str] = None
    tax_code: Optional[str] = None
