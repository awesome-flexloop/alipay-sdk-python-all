#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BillNotifyInfo import BillNotifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppEbppBillNotifyUploadModel(AlipayModel):
    bill_notify_info: Optional[List[BillNotifyInfo]] = None
    province_code: Optional[str] = None
    type: Optional[str] = None
