#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.StallKdsEntity import StallKdsEntity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StallEntity(AlipayModel):
    dish_ids: Optional[str] = None
    id: Optional[str] = None
    kds_list: Optional[List[StallKdsEntity]] = None
    merchant_id: Optional[str] = None
    printer_id: Optional[str] = None
    printer_name: Optional[str] = None
    printer_type: Optional[str] = None
    receipt_type: Optional[str] = None
    shop_id: Optional[str] = None
    stall_name: Optional[str] = None
    use: Optional[str] = None
