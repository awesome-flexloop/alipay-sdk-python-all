#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingQualificationReleaseModel(AlipayModel):
    biz_info: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    qual_id: Optional[str] = None
    qual_instance_id: Optional[str] = None
    user_id: Optional[str] = None
