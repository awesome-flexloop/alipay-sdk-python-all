#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AsrTtsSlsMessage(AlipayModel):
    acid: Optional[str] = None
    call_session_start_time: Optional[str] = None
    contact_id: Optional[str] = None
    content: Optional[str] = None
    device_session_start_time: Optional[str] = None
    device_type: Optional[str] = None
    end_time: Optional[str] = None
    interrupted: Optional[str] = None
    seq: Optional[str] = None
    start_time: Optional[str] = None
