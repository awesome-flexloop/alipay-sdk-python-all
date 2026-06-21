#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.WorkShiftParam import WorkShiftParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportIntelligentizeWorkshiftCreateModel(AlipayModel):
    city_code: Optional[str] = None
    corp_id: Optional[str] = None
    down_driver_count: Optional[str] = None
    ext_param: Optional[str] = None
    line_driver_count: Optional[str] = None
    line_key: Optional[str] = None
    request_id: Optional[str] = None
    service_task_name: Optional[str] = None
    up_driver_count: Optional[str] = None
    work_shift_param_list: Optional[List[WorkShiftParam]] = None
