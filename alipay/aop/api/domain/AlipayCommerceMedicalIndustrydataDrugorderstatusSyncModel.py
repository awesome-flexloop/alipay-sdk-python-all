#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PlatformDrugOrderStatusExtInfo import PlatformDrugOrderStatusExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataDrugorderstatusSyncModel(AlipayModel):
    alipay_drug_order_id: Optional[str] = None
    alipay_open_id: Optional[str] = None
    alipay_order_id: Optional[str] = None
    alipay_prescription_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    drug_order_status: Optional[str] = None
    ext_info: Optional[PlatformDrugOrderStatusExtInfo] = None
    merchant_user_id: Optional[str] = None
    out_drug_order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    out_prescription_id: Optional[str] = None
    platform_code: Optional[str] = None
