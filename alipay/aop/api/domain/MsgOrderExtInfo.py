#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MsgOrderExtInfo(AlipayModel):
    address: Optional[str] = None
    attachment_info: Optional[str] = None
    end_time: Optional[str] = None
    invoke_app_id: Optional[str] = None
    name: Optional[str] = None
    queue_number: Optional[str] = None
    reason: Optional[str] = None
    start_time: Optional[str] = None
    take_time: Optional[str] = None
    tips: Optional[str] = None
    wait_number: Optional[str] = None
    window: Optional[str] = None
