#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubPromoInfoVO(AlipayModel):
    cost_count: Optional[str] = None
    sub_type_name: Optional[str] = None
