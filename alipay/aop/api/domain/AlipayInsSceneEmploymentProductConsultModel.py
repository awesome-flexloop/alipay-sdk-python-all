#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsCompany import InsCompany
from alipay.aop.api.domain.InsPartnerOrganization import InsPartnerOrganization
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEmploymentProductConsultModel(AlipayModel):
    channel: Optional[str] = None
    merchant: Optional[InsCompany] = None
    partner_organization: Optional[InsPartnerOrganization] = None
    scene_code: Optional[str] = None
