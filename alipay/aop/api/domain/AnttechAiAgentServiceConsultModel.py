#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechAiAgentServiceConsultModel(AlipayModel):
    customer_id: Optional[str] = None
    device_info: Optional[str] = None
    message: Optional[str] = None
    request_id: Optional[str] = None
    service_id: Optional[str] = None
    session_id: Optional[str] = None
    stream: Optional[str] = None
