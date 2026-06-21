#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CommercializationCertificateInfo import CommercializationCertificateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarCommercializationCertificateAppendModel(AlipayModel):
    certificate_info: Optional[CommercializationCertificateInfo] = None
    open_id: Optional[str] = None
    operate_serial_number: Optional[str] = None
    operate_time: Optional[str] = None
    user_id: Optional[str] = None
