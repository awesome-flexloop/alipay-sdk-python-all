#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CollectLimitRuleDTO(AlipayModel):
    count: Optional[str] = None
    limit_time_type: Optional[str] = None
