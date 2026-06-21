#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NLResultDTO(AlipayModel):
    app_token: Optional[str] = None
    data: Optional[str] = None
    service_time_cost: Optional[str] = None
    service_token_cost: Optional[str] = None
    task_id: Optional[str] = None
    task_msg: Optional[str] = None
    task_status: Optional[str] = None
    task_type: Optional[str] = None
