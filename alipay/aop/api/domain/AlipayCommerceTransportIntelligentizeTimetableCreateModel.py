#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TimeTableLineInfo import TimeTableLineInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportIntelligentizeTimetableCreateModel(AlipayModel):
    city_code: Optional[str] = None
    corp_id: Optional[str] = None
    ext_param: Optional[str] = None
    line_info_list: Optional[List[TimeTableLineInfo]] = None
    request_id: Optional[str] = None
    service_task_name: Optional[str] = None
    timetable_task_type: Optional[str] = None
