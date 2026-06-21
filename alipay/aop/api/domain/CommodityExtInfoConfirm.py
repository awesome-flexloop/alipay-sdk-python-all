#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommodityExtInfoConfirm(AlipayModel):
    city_status: Optional[str] = None
    displayapp_id: Optional[str] = None
    mapping_displayapp_id: Optional[str] = None
    memo: Optional[str] = None
