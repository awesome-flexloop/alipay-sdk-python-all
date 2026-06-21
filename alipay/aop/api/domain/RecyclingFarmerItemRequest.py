#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecyclingFarmerItemRequest(AlipayModel):
    item_num: Optional[str] = None
    item_unit: Optional[str] = None
    sale_end_date: Optional[str] = None
    sale_start_date: Optional[str] = None
    tax_code: Optional[str] = None
