#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DailyUsage(AlipayModel):
    date: Optional[str] = None
    excess_usage: Optional[str] = None
    fee_item_code: Optional[str] = None
    fee_item_name: Optional[str] = None
    fee_item_unit: Optional[str] = None
    free_usage: Optional[str] = None
    resource_package_usage: Optional[str] = None
    total_usage: Optional[str] = None
