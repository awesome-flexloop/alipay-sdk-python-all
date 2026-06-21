#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingFacetofaceTwostageUseModel(AlipayModel):
    biz_sence: Optional[str] = None
    dynamic_id: Optional[str] = None
    ext_data: Optional[str] = None
    sence_no: Optional[str] = None
