#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SlowLog(AlipayModel):
    client_ip: Optional[str] = None
    collection_name: Optional[str] = None
    cost: Optional[str] = None
    execute_time: Optional[str] = None
    function_name: Optional[str] = None
    request_body: Optional[str] = None
    row_count: Optional[str] = None
