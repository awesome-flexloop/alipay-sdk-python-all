#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportParkingFeedbackSyncModel(AlipayModel):
    feedback_result: Optional[str] = None
    feedback_time: Optional[str] = None
    feedback_type: Optional[str] = None
    feedback_type_msg: Optional[str] = None
    out_serial_no: Optional[str] = None
    parking_id: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
