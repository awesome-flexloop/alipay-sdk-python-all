#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskInstanceInfo(AlipayModel):
    current_indicator: Optional[str] = None
    incentive_mode: Optional[str] = None
    incentive_rule: Optional[str] = None
    marker_promoted_count: Optional[str] = None
    max_incentive_count: Optional[str] = None
    published_point_amount: Optional[str] = None
    status: Optional[str] = None
    target_indicator: Optional[str] = None
    task_desc: Optional[str] = None
    task_end_time: Optional[str] = None
    task_img: Optional[str] = None
    task_instance_id: Optional[str] = None
    task_logo: Optional[str] = None
    task_name: Optional[str] = None
    task_rule_pic: Optional[str] = None
    task_start_time: Optional[str] = None
    task_template_id: Optional[str] = None
    task_type: Optional[str] = None
    test_point_amount: Optional[str] = None
    total_point_amount: Optional[str] = None
    unexchange_point_amount: Optional[str] = None
