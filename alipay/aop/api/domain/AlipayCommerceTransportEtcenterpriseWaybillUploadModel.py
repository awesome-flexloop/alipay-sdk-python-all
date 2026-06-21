#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcenterpriseWaybillUploadModel(AlipayModel):
    corp_id: Optional[str] = None
    corp_vehicle_id: Optional[str] = None
    deduct_type: Optional[str] = None
    highway_fee: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    waybill_end_address: Optional[str] = None
    waybill_end_time: Optional[str] = None
    waybill_fee: Optional[str] = None
    waybill_no: Optional[str] = None
    waybill_start_address: Optional[str] = None
    waybill_start_time: Optional[str] = None
    waybill_status: Optional[str] = None
