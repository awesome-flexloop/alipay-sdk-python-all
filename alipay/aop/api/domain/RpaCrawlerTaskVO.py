#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RpaCrawlerTaskVO(AlipayModel):
    algo_id: Optional[str] = None
    biz_goal: Optional[str] = None
    creative_code_list: Optional[str] = None
    creative_group_code: Optional[str] = None
    creative_group_version: Optional[str] = None
    crowd_id_list: Optional[str] = None
    deliver_unit_name: Optional[str] = None
    end_time: Optional[str] = None
    fatigue: Optional[str] = None
    plan_id: Optional[str] = None
    position_code: Optional[str] = None
    rule_id: Optional[str] = None
    start_time: Optional[str] = None
    strategy_id: Optional[str] = None
    task_id: Optional[str] = None
    white_list: Optional[str] = None
