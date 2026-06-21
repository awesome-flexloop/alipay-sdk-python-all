#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsureCompany import InsureCompany
from alipay.aop.api.domain.InsurePartnerOrganization import InsurePartnerOrganization
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundFlexiblestaffingInsureConsultModel(AlipayModel):
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    merchant: Optional[InsureCompany] = None
    partner_organization: Optional[InsurePartnerOrganization] = None
    product_code: Optional[str] = None
    scene_code: Optional[str] = None
