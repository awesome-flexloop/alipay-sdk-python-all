#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PlatformPrescriptionStatusExtInfo import PlatformPrescriptionStatusExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataPrescriptionstatusSyncModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_prescription_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    ext_info: Optional[PlatformPrescriptionStatusExtInfo] = None
    merchant_user_id: Optional[str] = None
    out_prescription_id: Optional[str] = None
    platform_code: Optional[str] = None
    prescription_status: Optional[str] = None
