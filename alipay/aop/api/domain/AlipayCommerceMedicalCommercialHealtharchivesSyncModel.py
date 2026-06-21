#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DentalInquiryArchivesInfo import DentalInquiryArchivesInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalCommercialHealtharchivesSyncModel(AlipayModel):
    age: Optional[str] = None
    archives_type: Optional[str] = None
    buyer_id: Optional[str] = None
    dental_inquiry_archives_info: Optional[DentalInquiryArchivesInfo] = None
    gender: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    user_name: Optional[str] = None
