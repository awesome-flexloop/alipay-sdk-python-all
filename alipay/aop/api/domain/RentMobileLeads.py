#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentMobileLeads(AlipayModel):
    call_duration: Optional[str] = None
    call_id: Optional[str] = None
    callback_url: Optional[str] = None
    caller_number: Optional[str] = None
    connected: Optional[str] = None
    record_url: Optional[str] = None
