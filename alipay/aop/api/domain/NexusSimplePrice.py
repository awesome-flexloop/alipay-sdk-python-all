#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Recurring import Recurring
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NexusSimplePrice(AlipayModel):
    active: Optional[str] = None
    id: Optional[str] = None
    metadata: Optional[str] = None
    recurring: Optional[Recurring] = None
    type: Optional[str] = None
    unit_amount: Optional[str] = None
