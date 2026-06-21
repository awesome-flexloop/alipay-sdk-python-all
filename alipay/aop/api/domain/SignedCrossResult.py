#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignedCrossResult(AlipayModel):
    pos_x: Optional[str] = None
    pos_y: Optional[str] = None
    seal_height: Optional[str] = None
    seal_id: Optional[str] = None
    seal_impression: Optional[str] = None
    seal_width: Optional[str] = None
