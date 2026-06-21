#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertDocDrivingLicense(AlipayModel):
    clazz: Optional[str] = None
    driving_license_no: Optional[str] = None
    encoded_img_main: Optional[str] = None
    encoded_img_vice: Optional[str] = None
    expire_date: Optional[str] = None
    file_no: Optional[str] = None
    name: Optional[str] = None
    valide_date: Optional[str] = None
