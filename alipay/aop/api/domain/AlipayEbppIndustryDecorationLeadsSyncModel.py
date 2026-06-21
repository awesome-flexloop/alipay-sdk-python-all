#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DecorationLeadsFeedbackContact import DecorationLeadsFeedbackContact
from alipay.aop.api.domain.DecorationLeadsFeedbackTransInfo import DecorationLeadsFeedbackTransInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryDecorationLeadsSyncModel(AlipayModel):
    company_name: Optional[str] = None
    contact: Optional[DecorationLeadsFeedbackContact] = None
    leads_biz_id: Optional[str] = None
    trans_info: Optional[DecorationLeadsFeedbackTransInfo] = None
