#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommercializationCertificateInfo import CommercializationCertificateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarCommercializationCertificateVerifyModel(AlipayModel):
    ant_store_id: Optional[str] = None
    certificate_use_info_list: Optional[List[CommercializationCertificateInfo]] = None
    has_freeze: Optional[str] = None
    open_id: Optional[str] = None
    operate_serial_number: Optional[str] = None
    operate_time: Optional[str] = None
    out_biz_order_id: Optional[str] = None
    user_id: Optional[str] = None
