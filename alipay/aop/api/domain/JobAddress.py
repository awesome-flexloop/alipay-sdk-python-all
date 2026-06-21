#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JobAddress(AlipayModel):
    address_name: Optional[str] = None
    detail: Optional[str] = None
    geo: Optional[str] = None
    region_code: Optional[str] = None
