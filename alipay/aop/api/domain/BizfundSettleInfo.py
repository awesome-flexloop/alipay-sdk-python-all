#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizfundSettleInfo(AlipayModel):
    settle_mode: Optional[str] = None
    settle_target_type: Optional[str] = None
