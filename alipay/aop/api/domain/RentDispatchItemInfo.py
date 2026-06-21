#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentDispatchItemInfo(AlipayModel):
    item_cnt: Optional[str] = None
    out_item_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    rent_days: Optional[str] = None
    rent_start_time: Optional[str] = None
