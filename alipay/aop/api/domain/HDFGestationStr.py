#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HDFGestationStr(AlipayModel):
    add_time: Optional[str] = None
    expected_date: Optional[str] = None
    gestation_str: Optional[str] = None
    is_gestation: Optional[str] = None
