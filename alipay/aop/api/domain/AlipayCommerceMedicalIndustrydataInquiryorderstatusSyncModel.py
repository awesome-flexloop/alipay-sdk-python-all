#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PlatformInquiryOrderStatusExtInfo import PlatformInquiryOrderStatusExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataInquiryorderstatusSyncModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_order_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    ext_info: Optional[PlatformInquiryOrderStatusExtInfo] = None
    merchant_order_status: Optional[str] = None
    merchant_user_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    platform_code: Optional[str] = None
