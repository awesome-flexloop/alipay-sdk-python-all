#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LotteryType(AlipayModel):
    lottery_type_id: Optional[str] = None
    lottery_type_name: Optional[str] = None
