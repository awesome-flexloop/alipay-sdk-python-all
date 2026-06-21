#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LicenseInfo(AlipayModel):
    agency: Optional[str] = None
    gmt_expire: Optional[str] = None
    gmt_start: Optional[str] = None
    license_id: Optional[str] = None
    license_name: Optional[str] = None
    pic_url: Optional[str] = None
    result: Optional[str] = None
    sequence: Optional[str] = None
    type: Optional[str] = None
