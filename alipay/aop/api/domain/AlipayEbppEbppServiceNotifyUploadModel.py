#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BillServiceInfo import BillServiceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppEbppServiceNotifyUploadModel(AlipayModel):
    bill_service_info: Optional[List[BillServiceInfo]] = None
    province_code: Optional[str] = None
    type: Optional[str] = None
