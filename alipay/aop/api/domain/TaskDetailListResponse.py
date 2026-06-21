#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TaskDetailResponse import TaskDetailResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskDetailListResponse(AlipayModel):
    task_detail_list_response: Optional[List[TaskDetailResponse]] = None
