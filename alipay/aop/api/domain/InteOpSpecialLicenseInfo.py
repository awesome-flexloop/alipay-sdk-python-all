#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteOpSpecialLicenseInfo(AlipayModel):
    special_license_pic: Optional[str] = None
    special_license_type: Optional[str] = None
