#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuditLicenseInfo(AlipayModel):
    license_name: Optional[str] = None
    license_no: Optional[str] = None
    license_pic_list: Optional[str] = None
    license_valid_date: Optional[str] = None
    out_door_pic: Optional[str] = None
