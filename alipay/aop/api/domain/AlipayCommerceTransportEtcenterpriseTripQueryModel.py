#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcenterpriseTripQueryModel(AlipayModel):
    corp_id: Optional[str] = None
    corp_vehicle_id: Optional[str] = None
    end_time: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    start_time: Optional[str] = None
    waybill_no: Optional[str] = None
