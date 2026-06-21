#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmEpRegistrationPlaceInfoClasses(AlipayModel):
    city: Optional[str] = None
    code: Optional[str] = None
    county: Optional[str] = None
    province: Optional[str] = None
