#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class YunTaskShopStatisticInfo(AlipayModel):
    received_number: Optional[str] = None
    status: Optional[str] = None
    task_end_time: Optional[str] = None
    task_name: Optional[str] = None
    task_start_time: Optional[str] = None
    task_template_id: Optional[str] = None
    task_type: Optional[str] = None
    total_marker_amount: Optional[str] = None
    total_point_amount: Optional[str] = None
    total_target_point: Optional[str] = None
