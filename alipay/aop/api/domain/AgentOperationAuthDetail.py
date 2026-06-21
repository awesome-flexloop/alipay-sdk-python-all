#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgentOperationAuthDetail(AlipayModel):
    product_code: Optional[str] = None
    sub_order_no: Optional[str] = None
