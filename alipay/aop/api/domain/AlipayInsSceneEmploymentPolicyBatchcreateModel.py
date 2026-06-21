#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsCompany import InsCompany
from alipay.aop.api.domain.InsEmployee import InsEmployee
from alipay.aop.api.domain.InsPartnerOrganization import InsPartnerOrganization
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEmploymentPolicyBatchcreateModel(AlipayModel):
    batch_no: Optional[str] = None
    channel: Optional[str] = None
    effect_start_time: Optional[str] = None
    employee_list: Optional[List[InsEmployee]] = None
    insure_time: Optional[str] = None
    merchant: Optional[InsCompany] = None
    out_biz_no: Optional[str] = None
    partner_organization: Optional[InsPartnerOrganization] = None
    period: Optional[str] = None
    recom_flow_no: Optional[str] = None
    scene_code: Optional[str] = None
