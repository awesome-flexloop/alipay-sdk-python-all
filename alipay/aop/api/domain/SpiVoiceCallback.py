#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpiVoiceCallback(AlipayModel):
    call_id: Optional[str] = None
    callee: Optional[str] = None
    duration: Optional[str] = None
    end_time: Optional[str] = None
    out_id: Optional[str] = None
    start_time: Optional[str] = None
    status_code: Optional[str] = None
