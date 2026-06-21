#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayGongyiAddressTest(AlipayModel):
    city: Optional[str] = None
    contury: Optional[str] = None
    street: Optional[str] = None
