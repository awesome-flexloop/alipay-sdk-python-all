#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingQualificationDataUploadModel(AlipayModel):
    biz_info: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    qualification_id: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
