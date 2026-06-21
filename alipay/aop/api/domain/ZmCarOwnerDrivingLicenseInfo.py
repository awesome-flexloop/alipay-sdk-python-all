#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmCarOwnerDrivingLicenseInfo(AlipayModel):
    license_expired_date: Optional[str] = None
    license_img: Optional[str] = None
    license_level: Optional[str] = None
    license_no: Optional[str] = None
    license_state: Optional[str] = None
    verification_level: Optional[str] = None
