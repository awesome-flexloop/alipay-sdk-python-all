#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsCompany import InsCompany
from alipay.aop.api.domain.InsEmployee import InsEmployee
from alipay.aop.api.domain.InsPartnerOrganization import InsPartnerOrganization
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsLGBDomainEvent(AlipayModel):
    employee: Optional[InsEmployee] = None
    event_place: Optional[str] = None
    event_time: Optional[str] = None
    event_type: Optional[str] = None
    merchant: Optional[InsCompany] = None
    partner_organization: Optional[InsPartnerOrganization] = None
    product_plan_id: Optional[str] = None
