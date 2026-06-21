#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EbppOrderItem(AlipayModel):
    alipay_item_id: Optional[str] = None
    biz_amount: Optional[str] = None
    biz_prod_id: Optional[str] = None
    extend_field: Optional[str] = None
    inst_item_id: Optional[str] = None
    linked_bill_no: Optional[str] = None
    status: Optional[str] = None
