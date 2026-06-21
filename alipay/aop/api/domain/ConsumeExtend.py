#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumeExtend(AlipayModel):
    mall_assign_store: Optional[str] = None
    recycle_industry: Optional[str] = None
