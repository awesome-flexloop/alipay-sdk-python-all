#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SalesSolutionExt(AlipayModel):
    batch_sign_count: Optional[str] = None
    price: Optional[str] = None
