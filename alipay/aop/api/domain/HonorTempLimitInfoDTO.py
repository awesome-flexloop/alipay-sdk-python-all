#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorTempLimitInfoDTO(AlipayModel):
    temp_available_limit: Optional[str] = None
    temp_credit_limit: Optional[str] = None
    temp_limit_valid_time: Optional[str] = None
