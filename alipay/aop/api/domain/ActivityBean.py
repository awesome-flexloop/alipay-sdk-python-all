#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityBean(AlipayModel):
    activity_id: Optional[str] = None
    amt: Optional[str] = None
    discount_sku_id: Optional[str] = None
    id_value: Optional[str] = None
    item_id: Optional[str] = None
    origin_sku_id: Optional[str] = None
    show_amt: Optional[str] = None
    type: Optional[str] = None
