#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossOrderApplyModel(AlipayModel):
    operation_type: Optional[str] = None
    order_no: Optional[str] = None
    order_type: Optional[str] = None
