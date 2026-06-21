#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CoordinateInfo(AlipayModel):
    content: Optional[str] = None
    end_x: Optional[str] = None
    end_y: Optional[str] = None
    start_x: Optional[str] = None
    start_y: Optional[str] = None
