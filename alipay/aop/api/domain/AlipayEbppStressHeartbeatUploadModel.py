#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.StressRequestItem import StressRequestItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppStressHeartbeatUploadModel(AlipayModel):
    exception: Optional[str] = None
    job_id: Optional[str] = None
    machine_status: Optional[str] = None
    report_detail: Optional[List[StressRequestItem]] = None
    report_time: Optional[str] = None
    task_id: Optional[str] = None
    total_time: Optional[str] = None
