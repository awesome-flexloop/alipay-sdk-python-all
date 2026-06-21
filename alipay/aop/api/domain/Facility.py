#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Facility(AlipayModel):
    category: Optional[str] = None
    category_name: Optional[str] = None
    facility_name: Optional[str] = None
