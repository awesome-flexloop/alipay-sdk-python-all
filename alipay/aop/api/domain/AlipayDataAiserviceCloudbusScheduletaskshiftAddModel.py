#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceCloudbusScheduletaskshiftAddModel(AlipayModel):
    app_version: Optional[str] = None
    city_code: Optional[str] = None
    corp_id: Optional[str] = None
    cycle_cnt: Optional[str] = None
    driver_cnt: Optional[str] = None
    ext_param: Optional[str] = None
    line_id: Optional[str] = None
    shift_date_list: Optional[str] = None
    task_name: Optional[str] = None
    work_schedule_pids: Optional[str] = None
