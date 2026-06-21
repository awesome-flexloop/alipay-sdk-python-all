#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsCompany import InsCompany
from alipay.aop.api.domain.InsPartnerOrganization import InsPartnerOrganization
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEmploymentGrouporderCreateModel(AlipayModel):
    effect_start_time: Optional[str] = None
    merchant: Optional[InsCompany] = None
    out_biz_no: Optional[str] = None
    partner_org_id: Optional[str] = None
    partner_organization: Optional[InsPartnerOrganization] = None
    period: Optional[str] = None
    recom_flow_no: Optional[str] = None
    scene_code: Optional[str] = None
