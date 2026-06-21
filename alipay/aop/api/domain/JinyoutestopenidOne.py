#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JinyoutestopenidOne(AlipayModel):
    c_1: Optional[str] = None
    q: Optional[str] = None
    q_1_open_id: Optional[str] = None
