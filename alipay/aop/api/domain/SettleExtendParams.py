#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SettleExtendParams(AlipayModel):
    royalty_finish: Optional[str] = None
    royalty_finish_amount: Optional[str] = None
