#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CustomConfigQueryVO import CustomConfigQueryVO
from alipay.aop.api.domain.LocationAuthConfigQueryVO import LocationAuthConfigQueryVO
from alipay.aop.api.domain.PatrolReportConfigVO import PatrolReportConfigVO
from alipay.aop.api.domain.VisitorConfigQueryVO import VisitorConfigQueryVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommunityInfoVO(AlipayModel):
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    community_id: Optional[str] = None
    community_name: Optional[str] = None
    contact_number: Optional[str] = None
    custom_config: Optional[CustomConfigQueryVO] = None
    detail: Optional[str] = None
    district_code: Optional[str] = None
    district_name: Optional[str] = None
    enable_monitor_room: Optional[str] = None
    location_auth_config: Optional[LocationAuthConfigQueryVO] = None
    out_community_id: Optional[str] = None
    patrol_report_config: Optional[PatrolReportConfigVO] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    visitor_config: Optional[VisitorConfigQueryVO] = None
