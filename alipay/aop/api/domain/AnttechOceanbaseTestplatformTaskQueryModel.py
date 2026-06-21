#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseTestplatformTaskQueryModel(AlipayModel):
    end_time: Optional[str] = None
    palyer: Optional[str] = None
    run_task_retry: Optional[str] = None
    run_task_time_out_minutes: Optional[str] = None
    start_time: Optional[str] = None
    test_cases: Optional[str] = None
    test_info: Optional[str] = None
    test_suite: Optional[str] = None
