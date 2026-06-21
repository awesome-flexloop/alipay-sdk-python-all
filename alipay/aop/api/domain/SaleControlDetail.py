#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SaleControlDetail(AlipayModel):
    crowd_type: Optional[str] = None
    lower_limit: Optional[str] = None
    passenger_type: Optional[str] = None
    up_limit: Optional[str] = None
