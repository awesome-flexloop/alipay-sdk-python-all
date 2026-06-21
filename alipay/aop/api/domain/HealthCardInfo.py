#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HealthCard import HealthCard
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HealthCardInfo(AlipayModel):
    cards: Optional[List[HealthCard]] = None
    receive_url: Optional[str] = None
