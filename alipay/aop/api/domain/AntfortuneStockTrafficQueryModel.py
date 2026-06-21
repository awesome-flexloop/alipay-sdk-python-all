#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockTrafficQueryModel(AlipayModel):
    inst_id: Optional[str] = None
    traffic_code: Optional[str] = None
