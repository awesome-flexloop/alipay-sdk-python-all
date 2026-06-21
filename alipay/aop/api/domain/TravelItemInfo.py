#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TravelItemInfo(AlipayModel):
    ext_info: Optional[str] = None
    item_desc: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    item_type: Optional[str] = None
    quantity: Optional[str] = None
    unit: Optional[str] = None
