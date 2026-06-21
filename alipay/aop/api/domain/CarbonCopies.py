#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarbonCopies(AlipayModel):
    email: Optional[str] = None
    name: Optional[str] = None
    recipient_id: Optional[str] = None
    routing_order: Optional[str] = None
