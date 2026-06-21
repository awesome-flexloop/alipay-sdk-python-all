#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UserTaskRightsSimpleDto import UserTaskRightsSimpleDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserNodeTaskSimpleDto(AlipayModel):
    biz_info: Optional[str] = None
    completed_time: Optional[str] = None
    out_user_task_id: Optional[str] = None
    sort: Optional[str] = None
    task_cycle: Optional[str] = None
    task_cycle_complete_count: Optional[str] = None
    task_cycle_dynamic_count: Optional[str] = None
    task_desc: Optional[str] = None
    task_id: Optional[str] = None
    task_image_url: Optional[str] = None
    task_name: Optional[str] = None
    task_node: Optional[str] = None
    task_url: Optional[str] = None
    user_task_id: Optional[str] = None
    user_task_rights_list: Optional[List[UserTaskRightsSimpleDto]] = None
    user_task_status: Optional[str] = None
