#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Address(AlipayModel):
    city: Optional[str] = None
    county: Optional[str] = None
    detail: Optional[str] = None
    province: Optional[str] = None
