#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasOperationtaskQueryModel(AlipayModel):
    operation_task_id: Optional[str] = None
    tenant_code: Optional[str] = None
