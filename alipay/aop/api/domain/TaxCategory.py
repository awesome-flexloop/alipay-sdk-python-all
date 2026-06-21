#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaxCategory(AlipayModel):
    description: Optional[str] = None
    item_category_name: Optional[str] = None
    item_name: Optional[str] = None
    parent_code: Optional[str] = None
    tax_code: Optional[str] = None
