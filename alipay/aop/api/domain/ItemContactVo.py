#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemContactVo(AlipayModel):
    consultation_mode: Optional[str] = None
    location: Optional[str] = None
    processing_time: Optional[str] = None
