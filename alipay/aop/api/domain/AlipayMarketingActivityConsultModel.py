#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConsultActivityInfo import ConsultActivityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityConsultModel(AlipayModel):
    consult_activity_info_list: Optional[List[ConsultActivityInfo]] = None
    merchant_access_mode: Optional[str] = None
    merchant_id: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
