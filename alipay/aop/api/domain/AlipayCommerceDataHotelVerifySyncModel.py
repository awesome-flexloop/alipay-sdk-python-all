#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CertifyConfig import CertifyConfig
from alipay.aop.api.domain.PsbHotelInfo import PsbHotelInfo
from alipay.aop.api.domain.ScenicExtInfo import ScenicExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDataHotelVerifySyncModel(AlipayModel):
    certify_config: Optional[CertifyConfig] = None
    code_values: Optional[str] = None
    ext_info: Optional[List[ScenicExtInfo]] = None
    psb_hotel_info: Optional[PsbHotelInfo] = None
    shop_id: Optional[str] = None
    source_code: Optional[str] = None
