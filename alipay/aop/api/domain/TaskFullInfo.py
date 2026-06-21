#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PrizeBaseInfo import PrizeBaseInfo
from alipay.aop.api.domain.TaskBaseInfo import TaskBaseInfo
from alipay.aop.api.domain.TaskMaterialInfo import TaskMaterialInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskFullInfo(AlipayModel):
    access_limit_count: Optional[str] = None
    last_acc_time: Optional[str] = None
    last_complete_time: Optional[str] = None
    last_receive_expire_time: Optional[str] = None
    last_signup_expire_time: Optional[str] = None
    last_signup_time: Optional[str] = None
    need_sign_up: Optional[str] = None
    period_current_complete_num: Optional[str] = None
    period_total_complete_num: Optional[str] = None
    periodic_accessed_num: Optional[str] = None
    periodic_dimension: Optional[str] = None
    prize_detail_list: Optional[List[PrizeBaseInfo]] = None
    send_camp_trigger_type: Optional[str] = None
    task_base_info: Optional[TaskBaseInfo] = None
    task_id: Optional[str] = None
    task_material: Optional[TaskMaterialInfo] = None
    task_process_status: Optional[str] = None
    valid_prize_list: Optional[List[PrizeBaseInfo]] = None
