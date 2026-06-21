#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAirXfgDsgModifyModel(AlipayModel):
    age: Optional[str] = None
    nam: Optional[str] = None
    sex: Optional[str] = None
    xbw: Optional[str] = None
