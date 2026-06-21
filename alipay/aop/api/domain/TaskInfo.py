#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskInfo(AlipayModel):
    earned_point: Optional[str] = None
    owner_type: Optional[str] = None
    task_code: Optional[str] = None
    task_desc: Optional[str] = None
    task_end_time: Optional[str] = None
    task_icon_url: Optional[str] = None
    task_name: Optional[str] = None
    task_remain_point: Optional[str] = None
    task_start_time: Optional[str] = None
    task_status: Optional[str] = None
    total_point: Optional[str] = None
