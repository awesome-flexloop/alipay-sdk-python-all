#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JTQueryDetails(AlipayModel):
    bill_code: Optional[str] = None
    desc: Optional[str] = None
    next_network_area_name: Optional[str] = None
    next_network_city_name: Optional[str] = None
    next_network_province_name: Optional[str] = None
    next_stop_name: Optional[str] = None
    problem_type: Optional[str] = None
    remark: Optional[str] = None
    scan_network_area: Optional[str] = None
    scan_network_city: Optional[str] = None
    scan_network_contact: Optional[str] = None
    scan_network_id: Optional[str] = None
    scan_network_name: Optional[str] = None
    scan_network_province: Optional[str] = None
    scan_time: Optional[str] = None
    scan_type: Optional[str] = None
    staff_contact: Optional[str] = None
    staff_name: Optional[str] = None
