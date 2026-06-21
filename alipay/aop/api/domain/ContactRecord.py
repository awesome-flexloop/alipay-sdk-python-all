#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContactRecord(AlipayModel):
    call_duration: Optional[str] = None
    call_time: Optional[str] = None
    callee_mobile: Optional[str] = None
    caller_mobile: Optional[str] = None
    pick_up_time: Optional[str] = None
    status: Optional[str] = None
