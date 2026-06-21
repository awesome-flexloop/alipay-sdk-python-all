#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceCloudbusSchedualtaskAddModel(AlipayModel):
    app_version: Optional[str] = None
    city_code: Optional[str] = None
    corp_id: Optional[str] = None
    down_bus_cnt: Optional[str] = None
    ext_param: Optional[str] = None
    line_id: Optional[str] = None
    partner_id: Optional[str] = None
    task_name: Optional[str] = None
    time_table_pid: Optional[str] = None
    up_bus_cnt: Optional[str] = None
