#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.QualificationConsultInfo import QualificationConsultInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingQualificationConsultModel(AlipayModel):
    biz_context: Optional[str] = None
    open_id: Optional[str] = None
    qual_consult_infos: Optional[List[QualificationConsultInfo]] = None
    user_id: Optional[str] = None
