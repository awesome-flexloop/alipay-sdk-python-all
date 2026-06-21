#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Recording(AlipayModel):
    agent_id: Optional[str] = None
    agent_name: Optional[str] = None
    contact_id: Optional[str] = None
    duration: Optional[str] = None
    file_name: Optional[str] = None
    file_url: Optional[str] = None
    start_time: Optional[str] = None
