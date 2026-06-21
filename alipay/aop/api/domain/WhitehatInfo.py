#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WhitehatInfo(AlipayModel):
    coin: Optional[str] = None
    history_coin: Optional[str] = None
    level: Optional[str] = None
