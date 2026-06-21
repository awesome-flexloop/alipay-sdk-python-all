#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EpAdminLicensePermissionTableInfo import EpAdminLicensePermissionTableInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpAdminLicenseInfo(AlipayModel):
    dsr: Optional[str] = None
    issue_date: Optional[str] = None
    source: Optional[str] = None
    xkbg: Optional[EpAdminLicensePermissionTableInfo] = None
    xkjg: Optional[str] = None
    xknr: Optional[str] = None
    xksxmc: Optional[str] = None
