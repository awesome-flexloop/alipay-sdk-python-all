#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemPackage(AlipayModel):
    commodity_code: Optional[str] = None
    commodity_name: Optional[str] = None
    effective_period_num: Optional[str] = None
    effective_period_type: Optional[str] = None
    spec_code: Optional[str] = None
    spec_name: Optional[str] = None
