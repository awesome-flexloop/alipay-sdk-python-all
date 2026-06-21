#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueueInfo(AlipayModel):
    current_num: Optional[str] = None
    dining_num: Optional[str] = None
    queue_num: Optional[str] = None
    still_wait_time: Optional[str] = None
    table_type: Optional[str] = None
    wait_num: Optional[str] = None
    waiting_time: Optional[str] = None
