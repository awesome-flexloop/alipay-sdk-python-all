#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IntentionAreaInfo(AlipayModel):
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    region_code: Optional[str] = None
    region_name: Optional[str] = None
