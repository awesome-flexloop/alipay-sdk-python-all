#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TaskOperationLog import TaskOperationLog
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AbnTaskInfo(AlipayModel):
    extens_info: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    handler_id: Optional[str] = None
    handler_nick: Optional[str] = None
    task_desc: Optional[str] = None
    task_id: Optional[str] = None
    task_level: Optional[str] = None
    task_name: Optional[str] = None
    task_operation_logs: Optional[List[TaskOperationLog]] = None
    task_status: Optional[str] = None
    task_type: Optional[str] = None
