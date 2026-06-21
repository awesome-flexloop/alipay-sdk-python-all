#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsureCompany import InsureCompany
from alipay.aop.api.domain.InsureEmployee import InsureEmployee
from alipay.aop.api.domain.InsurePartnerOrganization import InsurePartnerOrganization
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EmployeeInsureDomainEvent(AlipayModel):
    employee: Optional[InsureEmployee] = None
    event_place: Optional[str] = None
    event_time: Optional[str] = None
    event_type: Optional[str] = None
    merchant: Optional[InsureCompany] = None
    partner_organization: Optional[InsurePartnerOrganization] = None
    product_plan_id: Optional[str] = None
