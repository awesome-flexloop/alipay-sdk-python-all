#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ZmCarOwnerDrivingLicenseInfo import ZmCarOwnerDrivingLicenseInfo
from alipay.aop.api.domain.ZmCarOwnerIdentityInfo import ZmCarOwnerIdentityInfo
from alipay.aop.api.domain.ZmCarOwnerVehicleInfo import ZmCarOwnerVehicleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmCarOwnerNotifyContent(AlipayModel):
    driving_license_info: Optional[ZmCarOwnerDrivingLicenseInfo] = None
    identity_info: Optional[ZmCarOwnerIdentityInfo] = None
    open_status: Optional[str] = None
    vehicle_info_list: Optional[List[ZmCarOwnerVehicleInfo]] = None
