#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceSubTaskQueryOpenapiResult(AlipayModel):
    end_time: Optional[str] = None
    ext_info: Optional[str] = None
    result_code: Optional[str] = None
    result_msg: Optional[str] = None
    start_time: Optional[str] = None
    sub_task_id: Optional[str] = None
    sub_task_status: Optional[str] = None
    sub_task_type: Optional[str] = None
