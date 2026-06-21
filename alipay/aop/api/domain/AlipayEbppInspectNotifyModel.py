#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInspectNotifyModel(AlipayModel):
    function_name: Optional[str] = None
    job_id: Optional[str] = None
    log_url: Optional[str] = None
    result: Optional[str] = None
    status: Optional[str] = None
    timing: Optional[str] = None
