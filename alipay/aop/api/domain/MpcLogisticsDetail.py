#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpcLogisticsDetail(AlipayModel):
    occur_time: Optional[str] = None
    stand_desc: Optional[str] = None
