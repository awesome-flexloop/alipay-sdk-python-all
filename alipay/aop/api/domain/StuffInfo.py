#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StuffInfo(AlipayModel):
    description: Optional[str] = None
    ext_info: Optional[str] = None
    item_name: Optional[str] = None
    sku_no: Optional[str] = None
    standard_description: Optional[str] = None
