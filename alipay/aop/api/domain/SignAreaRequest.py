#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignAreaRequest(AlipayModel):
    pos_page: Optional[str] = None
    pos_x: Optional[str] = None
    pos_y: Optional[str] = None
