#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IncentiveMode import IncentiveMode
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SupervisorTaskInstanceDTO(AlipayModel):
    incentive_mode: Optional[IncentiveMode] = None
    receive_point: Optional[str] = None
    task_desc: Optional[str] = None
    task_end_time: Optional[str] = None
    task_name: Optional[str] = None
    task_rule_pic: Optional[str] = None
    task_start_time: Optional[str] = None
    template_status: Optional[str] = None
    test_point_amount: Optional[str] = None
