#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecyclinginvoiceOrderAuditItem(AlipayModel):
    item_num: Optional[str] = None
    item_total_amount: Optional[str] = None
    item_unit_amount: Optional[str] = None
    order_item_id: Optional[str] = None
