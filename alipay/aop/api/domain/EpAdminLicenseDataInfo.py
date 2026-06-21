#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpAdminLicenseInfo import EpAdminLicenseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpAdminLicenseDataInfo(AlipayModel):
    hits: Optional[List[EpAdminLicenseInfo]] = None
    total: Optional[str] = None
