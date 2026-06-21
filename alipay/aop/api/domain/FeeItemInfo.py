#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FeeItemInfo(AlipayModel):
    fee_item_code: Optional[str] = None
    fee_item_name: Optional[str] = None
    percent: Optional[str] = None
    total_value: Optional[str] = None
    unit: Optional[str] = None
    used_value: Optional[str] = None
