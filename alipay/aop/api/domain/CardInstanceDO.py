#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardInstanceDO(AlipayModel):
    card_id: Optional[str] = None
    level: Optional[str] = None
    max_level: Optional[str] = None
    name: Optional[str] = None
