#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarMaintainOrderserverNotifyModel(AlipayModel):
    change_cost: Optional[str] = None
    change_desc: Optional[str] = None
    order_no: Optional[str] = None
