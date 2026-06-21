#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherGoodsQuantitySpecificationInfo(AlipayModel):
    directional_type: Optional[str] = None
    specification_quantity: Optional[str] = None
    specification_unit: Optional[str] = None
