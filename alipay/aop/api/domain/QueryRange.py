#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryRange(AlipayModel):
    end: Optional[str] = None
    include_end: Optional[str] = None
    include_start: Optional[str] = None
    start: Optional[str] = None
