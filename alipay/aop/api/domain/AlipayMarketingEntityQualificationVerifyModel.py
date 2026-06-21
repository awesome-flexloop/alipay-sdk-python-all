#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingEntityQualificationVerifyModel(AlipayModel):
    biz_no: Optional[str] = None
    entity_id: Optional[str] = None
    entity_info: Optional[str] = None
    entity_type: Optional[str] = None
    fund_scene: Optional[str] = None
