#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoMallLogisticsUploadModel(AlipayModel):
    cp_code: Optional[str] = None
    dispute_id: Optional[str] = None
    logistics_no: Optional[str] = None
