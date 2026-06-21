#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BrandRankDTO(AlipayModel):
    brand_name: Optional[str] = None
    rank: Optional[str] = None
    trd_amt_index: Optional[str] = None
