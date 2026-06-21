#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduCheckInRecord(AlipayModel):
    check_in_picture: Optional[str] = None
    check_in_result: Optional[str] = None
    check_in_source_type: Optional[str] = None
    check_in_status: Optional[str] = None
    check_in_time: Optional[str] = None
    check_in_type: Optional[str] = None
    check_out_picture: Optional[str] = None
    check_out_time: Optional[str] = None
    employee_no: Optional[str] = None
    inst_id: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    min_stay_minutes: Optional[str] = None
    name: Optional[str] = None
    node_id: Optional[str] = None
    node_name: Optional[str] = None
    place_id: Optional[str] = None
    place_name: Optional[str] = None
    roster_id: Optional[str] = None
    user_check_in_id: Optional[str] = None
