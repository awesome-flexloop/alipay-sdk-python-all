#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RainysCompelxTypeWeakRefTwo(AlipayModel):
    demo_emtpy_prod_vv: Optional[str] = None
    demo_weak_empty: Optional[str] = None
    demo_weak_value: Optional[str] = None
