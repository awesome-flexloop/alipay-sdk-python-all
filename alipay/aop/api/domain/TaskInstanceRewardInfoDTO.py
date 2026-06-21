#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskInstanceRewardInfoDTO(AlipayModel):
    current_num: Optional[str] = None
    guided_finish_time: Optional[str] = None
    hunter_id: Optional[str] = None
    hunter_open_id: Optional[str] = None
    published_amount: Optional[str] = None
    receive_time: Optional[str] = None
    target_num: Optional[str] = None
    task_instance_id: Optional[str] = None
    total_amount: Optional[str] = None
