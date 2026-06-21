#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DynamicAwardConfigDataDto(AlipayModel):
    count_limit: Optional[str] = None
    dynamic_award_count: Optional[str] = None
