#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduWorkAddress(AlipayModel):
    address: Optional[str] = None
    city: Optional[str] = None
    district_name: Optional[str] = None
    province: Optional[str] = None
    street_name: Optional[str] = None
