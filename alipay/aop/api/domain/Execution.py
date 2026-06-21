#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Execution(AlipayModel):
    cost: Optional[str] = None
    env_id: Optional[str] = None
    function_name: Optional[str] = None
    status: Optional[str] = None
    time: Optional[str] = None
    trace_id: Optional[str] = None
