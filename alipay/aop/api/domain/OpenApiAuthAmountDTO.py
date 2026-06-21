#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiAuthAmountDTO(AlipayModel):
    amount: Optional[str] = None
    auth_factor: Optional[str] = None
    currency: Optional[str] = None
