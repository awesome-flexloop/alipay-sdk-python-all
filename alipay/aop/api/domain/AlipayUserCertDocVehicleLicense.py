#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertDocVehicleLicense(AlipayModel):
    encoded_img_main: Optional[str] = None
    encoded_img_vice: Optional[str] = None
    engine_no: Optional[str] = None
    issue_date: Optional[str] = None
    model: Optional[str] = None
    owner: Optional[str] = None
    plate_no: Optional[str] = None
    register_date: Optional[str] = None
    vin: Optional[str] = None
