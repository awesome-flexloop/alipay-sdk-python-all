#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ParkingChargeInfo import ParkingChargeInfo
from alipay.aop.api.domain.ParkingMembershipInfo import ParkingMembershipInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportParkingEnterinfoSyncModel(AlipayModel):
    agreement_query: Optional[str] = None
    charge_info_list: Optional[List[ParkingChargeInfo]] = None
    entrance_name: Optional[str] = None
    entrance_number: Optional[str] = None
    free_enter_minutes: Optional[str] = None
    in_time: Optional[str] = None
    is_encrypt_plate_no: Optional[str] = None
    membership_info: Optional[ParkingMembershipInfo] = None
    need_charge: Optional[str] = None
    open_appid: Optional[str] = None
    open_id: Optional[str] = None
    out_serial_no: Optional[str] = None
    parking_id: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    service_url: Optional[str] = None
