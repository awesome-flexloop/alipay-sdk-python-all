#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Area import Area
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportIntelligentizeFlowodanalysCreateModel(AlipayModel):
    area_city: Optional[str] = None
    area_code: Optional[str] = None
    area_selected: Optional[Area] = None
    city_code: Optional[str] = None
    corp_id: Optional[str] = None
    cross_city: Optional[str] = None
    crowd_label: Optional[str] = None
    data_month: Optional[str] = None
    data_time: Optional[str] = None
    ext_param: Optional[str] = None
    flow_od_analysis_task_type: Optional[str] = None
    line_name: Optional[str] = None
    pattern: Optional[str] = None
    precision: Optional[str] = None
    request_id: Optional[str] = None
    service_task_name: Optional[str] = None
    station_name: Optional[str] = None
    time_division: Optional[str] = None
    traffic_type: Optional[str] = None
    trans_type: Optional[str] = None
