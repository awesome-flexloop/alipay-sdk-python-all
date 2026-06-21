#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentSubscribeLeads(AlipayModel):
    appointment_date: Optional[str] = None
    appointment_time: Optional[str] = None
    remarks: Optional[str] = None
    renter_mobile_num: Optional[str] = None
    renter_name: Optional[str] = None
    room_code: Optional[str] = None
