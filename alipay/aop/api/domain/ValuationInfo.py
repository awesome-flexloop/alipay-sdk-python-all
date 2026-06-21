#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ValuationInfo(AlipayModel):
    valuate_price: Optional[str] = None
    valuate_supplier: Optional[str] = None
    valuate_time: Optional[str] = None
