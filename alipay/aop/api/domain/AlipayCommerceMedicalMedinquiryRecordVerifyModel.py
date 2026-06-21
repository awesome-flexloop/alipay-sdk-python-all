#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMedinquiryRecordVerifyModel(AlipayModel):
    open_id: Optional[str] = None
    out_biz_id: Optional[str] = None
    out_user_type: Optional[str] = None
    user_id: Optional[str] = None
