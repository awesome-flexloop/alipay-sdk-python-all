#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityLimitationDTO(AlipayModel):
    limit_num: Optional[str] = None
    limit_type: Optional[str] = None
    limited: Optional[str] = None
