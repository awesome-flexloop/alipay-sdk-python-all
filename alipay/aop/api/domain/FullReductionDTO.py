#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FullReductionDTO(AlipayModel):
    full_reduction_only: Optional[str] = None
    full_reduction_sku_id: Optional[str] = None
    min_consumption: Optional[str] = None
    min_nums: Optional[str] = None
    promotion_sku_id: Optional[str] = None
    reduction_amount: Optional[str] = None
