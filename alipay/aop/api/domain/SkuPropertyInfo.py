#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SkuPropertyValue import SkuPropertyValue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SkuPropertyInfo(AlipayModel):
    key: Optional[str] = None
    value: Optional[List[SkuPropertyValue]] = None
