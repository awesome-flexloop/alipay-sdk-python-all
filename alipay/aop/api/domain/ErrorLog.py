#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ErrorLog(AlipayModel):
    datetime: Optional[str] = None
    error_msg: Optional[str] = None
    logon_id: Optional[str] = None
    mobile: Optional[str] = None
    trace_id: Optional[str] = None
