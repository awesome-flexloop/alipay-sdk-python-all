#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleOdItem(AlipayModel):
    cluster_class: Optional[str] = None
    direction: Optional[str] = None
    end_load: Optional[str] = None
    end_load_percent: Optional[str] = None
    end_name: Optional[str] = None
    end_num: Optional[str] = None
    line_id: Optional[str] = None
    start_load: Optional[str] = None
    start_name: Optional[str] = None
    start_num: Optional[str] = None
    time_period: Optional[str] = None
