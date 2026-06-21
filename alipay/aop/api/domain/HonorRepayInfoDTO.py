#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorRepayInfoDTO(AlipayModel):
    interest: Optional[str] = None
    principal: Optional[str] = None
    total_amount: Optional[str] = None
