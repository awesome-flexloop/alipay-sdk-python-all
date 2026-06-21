#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CarInfo import CarInfo
from alipay.aop.api.domain.CarfinRegistrationInfo import CarfinRegistrationInfo
from alipay.aop.api.domain.CarfinVehicleVerificationInfo import CarfinVehicleVerificationInfo
from alipay.aop.api.domain.DMVLocation import DMVLocation
from alipay.aop.api.domain.DrivingLicenseInfo import DrivingLicenseInfo
from alipay.aop.api.domain.FileDetail import FileDetail
from alipay.aop.api.domain.ValuationInfo import ValuationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistCarfinInstinfoNotifyModel(AlipayModel):
    apply_no: Optional[str] = None
    car_info: Optional[CarInfo] = None
    dmv_location: Optional[DMVLocation] = None
    driving_license_info: Optional[DrivingLicenseInfo] = None
    file_list: Optional[List[FileDetail]] = None
    out_apply_no: Optional[str] = None
    postback_list: Optional[str] = None
    postback_scene: Optional[str] = None
    registration_info: Optional[CarfinRegistrationInfo] = None
    valuation_info: Optional[ValuationInfo] = None
    vehicle_verification_info: Optional[CarfinVehicleVerificationInfo] = None
