#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasOperationtaskModifyModel(AlipayModel):
    comment: Optional[str] = None
    config: Optional[str] = None
    crowd_id: Optional[str] = None
    operation_task_name: Optional[str] = None
    operation_task_type: Optional[str] = None
    plan_end_time: Optional[str] = None
    plan_start_time: Optional[str] = None
    status: Optional[str] = None
    tenant_code: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
