#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Shift(AlipayModel):
    end: Optional[str] = None
    shift_id: Optional[str] = None
    start: Optional[str] = None
