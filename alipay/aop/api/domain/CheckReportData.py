#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VehicleCheckDetailItem import VehicleCheckDetailItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CheckReportData(AlipayModel):
    buyback_auth: Optional[str] = None
    report_origin_code: Optional[str] = None
    vehicle_check_detail: Optional[List[VehicleCheckDetailItem]] = None
    vehicle_check_url: Optional[str] = None
    vehicle_exclusions: Optional[str] = None
    vehicle_score: Optional[str] = None
