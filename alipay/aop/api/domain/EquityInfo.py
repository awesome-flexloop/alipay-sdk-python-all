#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EquityInfo(AlipayModel):
    description: Optional[str] = None
    ext_info: Optional[str] = None
    logo: Optional[str] = None
    name: Optional[str] = None
    status: Optional[str] = None
    url: Optional[str] = None
    value: Optional[str] = None
