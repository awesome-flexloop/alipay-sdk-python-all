#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskStatusInfo(AlipayModel):
    channel_info: Optional[str] = None
    complete_count: Optional[str] = None
    complete_time: Optional[str] = None
    periodic_acc_count: Optional[str] = None
    receive_expire_time: Optional[str] = None
    signup_expire_time: Optional[str] = None
    signup_time: Optional[str] = None
    status: Optional[str] = None
    sub_status: Optional[str] = None
    task_id: Optional[str] = None
