#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Streetnumber(AlipayModel):
    direction: Optional[str] = None
    distance: Optional[str] = None
    location: Optional[str] = None
    number: Optional[str] = None
    street: Optional[str] = None
