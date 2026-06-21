#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeviceApplyOrderItemDto(AlipayModel):
    apply_amount: Optional[str] = None
    billed: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    model_number: Optional[str] = None
    selling_price: Optional[str] = None
    sn_list: Optional[str] = None
    supplier_id: Optional[str] = None
