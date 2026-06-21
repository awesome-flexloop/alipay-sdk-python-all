#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DetectResult(AlipayModel):
    detect_result: Optional[str] = None
    detect_status: Optional[str] = None
    event_code: Optional[str] = None
