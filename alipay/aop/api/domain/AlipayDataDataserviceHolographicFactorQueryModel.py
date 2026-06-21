#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HoloGraphicContactInfo import HoloGraphicContactInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceHolographicFactorQueryModel(AlipayModel):
    biz_id: Optional[str] = None
    cert_no: Optional[str] = None
    contact_info_list: Optional[List[HoloGraphicContactInfo]] = None
    isv_feature: Optional[str] = None
    mobile: Optional[str] = None
    user_name: Optional[str] = None
