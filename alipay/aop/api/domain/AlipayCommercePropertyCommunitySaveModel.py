#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CustomConfigVO import CustomConfigVO
from alipay.aop.api.domain.LocationAuthConfigVO import LocationAuthConfigVO
from alipay.aop.api.domain.SavePatrolReportConfigVO import SavePatrolReportConfigVO
from alipay.aop.api.domain.VisitorConfigVO import VisitorConfigVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePropertyCommunitySaveModel(AlipayModel):
    action: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    community_id: Optional[str] = None
    community_name: Optional[str] = None
    contact_number: Optional[str] = None
    custom_config: Optional[CustomConfigVO] = None
    detail: Optional[str] = None
    district_code: Optional[str] = None
    district_name: Optional[str] = None
    enable_monitor_room: Optional[str] = None
    location_auth_config: Optional[LocationAuthConfigVO] = None
    out_community_id: Optional[str] = None
    patrol_report_config: Optional[SavePatrolReportConfigVO] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    visitor_config: Optional[VisitorConfigVO] = None
