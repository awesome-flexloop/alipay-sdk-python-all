#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNcoilopenOrderCreateModel(AlipayModel):
    delivery_plan: Optional[str] = None
    order_describe: Optional[str] = None
    rebate_pid: Optional[str] = None
    reference_id: Optional[str] = None
