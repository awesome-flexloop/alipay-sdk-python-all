#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubCheckLabel(AlipayModel):
    hit_strategy: Optional[str] = None
    rate: Optional[str] = None
    sub_label: Optional[str] = None
