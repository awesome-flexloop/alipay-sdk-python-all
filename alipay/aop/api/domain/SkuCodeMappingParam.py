#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SkuCodeMappingParam(AlipayModel):
    source_sku_code: Optional[str] = None
    target_sku_code: Optional[str] = None
