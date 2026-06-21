#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NimitzCell(AlipayModel):
    b_val: Optional[str] = None
    d_val: Optional[str] = None
    i_64_val: Optional[str] = None
    s_val: Optional[str] = None
