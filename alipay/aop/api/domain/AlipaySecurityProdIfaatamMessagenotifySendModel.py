#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VehicleMessageInfo import VehicleMessageInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdIfaatamMessagenotifySendModel(AlipayModel):
    biz_type: Optional[str] = None
    box_did: Optional[str] = None
    business_id: Optional[str] = None
    car_info_seq_no: Optional[str] = None
    partner_id: Optional[str] = None
    tbox_time: Optional[str] = None
    vehicle_message_info: Optional[VehicleMessageInfo] = None
