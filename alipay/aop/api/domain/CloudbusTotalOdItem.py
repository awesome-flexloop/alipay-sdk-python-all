#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudbusTotalOdItem(AlipayModel):
    code: Optional[str] = None
    message: Optional[str] = None
    totalod: Optional[str] = None
    weekend_od: Optional[str] = None
    workday_od: Optional[str] = None
