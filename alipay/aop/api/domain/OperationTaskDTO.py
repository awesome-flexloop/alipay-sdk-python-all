#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OperationTaskDTO(AlipayModel):
    comment: Optional[str] = None
    operation_task_id: Optional[str] = None
    operation_task_name: Optional[str] = None
    operation_task_type: Optional[str] = None
    plan_end_time: Optional[str] = None
    plan_start_time: Optional[str] = None
    reject_comment: Optional[str] = None
    status: Optional[str] = None
    status_name: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
