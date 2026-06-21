#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsAutoCarownerUserdataSyncModel(AlipayModel):
    car_engine_no: Optional[str] = None
    car_frame_no: Optional[str] = None
    car_model: Optional[str] = None
    car_no: Optional[str] = None
    cert_no: Optional[str] = None
    com_id: Optional[str] = None
    first_register_date: Optional[str] = None
    out_leads_id: Optional[str] = None
    send_time: Optional[str] = None
