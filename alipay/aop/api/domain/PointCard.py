#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PointCard(AlipayModel):
    desc: Optional[str] = None
    end_time: Optional[str] = None
    logo: Optional[str] = None
    name: Optional[str] = None
    start_time: Optional[str] = None
    type: Optional[str] = None
