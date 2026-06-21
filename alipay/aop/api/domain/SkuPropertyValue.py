#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SkuPropertyValue(AlipayModel):
    out_pv_id: Optional[str] = None
    value: Optional[str] = None
