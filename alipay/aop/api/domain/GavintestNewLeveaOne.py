#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GavintestNewLeveaOne(AlipayModel):
    boolen: Optional[str] = None
    ces: Optional[str] = None
    des: Optional[str] = None
    str: Optional[str] = None
