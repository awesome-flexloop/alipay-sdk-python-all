#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ISVLogSync(AlipayModel):
    application: Optional[str] = None
    error_code: Optional[str] = None
    error_msg: Optional[str] = None
    exception_stack_trace: Optional[str] = None
    execution_millis: Optional[str] = None
    interface_name: Optional[str] = None
    success: Optional[str] = None
    sync_type: Optional[str] = None
    timestamp: Optional[str] = None
