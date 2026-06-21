#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WorkShiftParam(AlipayModel):
    ext_param: Optional[str] = None
    optimize_type: Optional[str] = None
    work_schedule_service_task_id: Optional[str] = None
    work_shift_date: Optional[str] = None
