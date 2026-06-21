#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpAdminLicensePermissionTableInfo(AlipayModel):
    splb: Optional[str] = None
    xkjdrq: Optional[str] = None
    xkjzrq: Optional[str] = None
    xzxujdwh: Optional[str] = None
