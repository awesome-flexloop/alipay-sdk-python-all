#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskInstanceInfoDTO(AlipayModel):
    complete_time: Optional[str] = None
    current_num: Optional[str] = None
    max_incentive_count: Optional[str] = None
    published_amount: Optional[str] = None
    receive_time: Optional[str] = None
    reward_type: Optional[str] = None
    status: Optional[str] = None
    target_num: Optional[str] = None
    task_name: Optional[str] = None
    task_type: Optional[str] = None
    total_amount: Optional[str] = None
