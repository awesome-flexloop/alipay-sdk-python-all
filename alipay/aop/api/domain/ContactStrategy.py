#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContactStrategy(AlipayModel):
    expect_call_time: Optional[str] = None
    latest_call_time: Optional[str] = None
    param_type: Optional[str] = None
