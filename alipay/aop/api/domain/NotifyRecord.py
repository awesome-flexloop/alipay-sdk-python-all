#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NotifyRecord(AlipayModel):
    acid: Optional[str] = None
    belong_data_code: Optional[str] = None
    belong_data_id: Optional[str] = None
    content: Optional[str] = None
    customer_id: Optional[str] = None
    customer_name: Optional[str] = None
    receiver: Optional[str] = None
    send_time: Optional[str] = None
    send_type: Optional[str] = None
    sender: Optional[str] = None
    task_code: Optional[str] = None
