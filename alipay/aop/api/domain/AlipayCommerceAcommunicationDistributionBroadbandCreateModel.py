#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationDistributionBroadbandCreateModel(AlipayModel):
    address_detail: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    channel: Optional[str] = None
    city_code: Optional[str] = None
    contact_phone_number: Optional[str] = None
    district_code: Optional[str] = None
    order_id: Optional[str] = None
    province_code: Optional[str] = None
    scene: Optional[str] = None
    sms_code: Optional[str] = None
