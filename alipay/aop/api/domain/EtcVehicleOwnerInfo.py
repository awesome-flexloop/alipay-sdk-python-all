#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EtcVehicleOwnerInfo(AlipayModel):
    vi_owner_address: Optional[str] = None
    vi_owner_cert_end_date: Optional[str] = None
    vi_owner_cert_no: Optional[str] = None
    vi_owner_cert_start_date: Optional[str] = None
    vi_owner_cert_type: Optional[str] = None
    vi_owner_city: Optional[str] = None
    vi_owner_contact: Optional[str] = None
    vi_owner_district: Optional[str] = None
    vi_owner_name: Optional[str] = None
    vi_owner_province: Optional[str] = None
    vi_owner_type: Optional[str] = None
