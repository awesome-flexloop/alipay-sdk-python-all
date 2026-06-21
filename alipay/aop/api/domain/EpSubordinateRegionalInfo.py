#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpSubordinateRegionalInfo(AlipayModel):
    city: Optional[str] = None
    province: Optional[str] = None
