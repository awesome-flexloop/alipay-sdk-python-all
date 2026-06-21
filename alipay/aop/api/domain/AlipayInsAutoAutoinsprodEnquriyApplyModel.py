#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AgentOrganization import AgentOrganization
from alipay.aop.api.domain.ApplyBusinessCity import ApplyBusinessCity
from alipay.aop.api.domain.Car import Car
from alipay.aop.api.domain.InsPerson import InsPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsAutoAutoinsprodEnquriyApplyModel(AlipayModel):
    agent: Optional[InsPerson] = None
    agent_open_id: Optional[str] = None
    agent_organization: Optional[AgentOrganization] = None
    agent_tech_organization: Optional[AgentOrganization] = None
    agent_user_id: Optional[str] = None
    applicant: Optional[InsPerson] = None
    apply_business_city: Optional[ApplyBusinessCity] = None
    car: Optional[Car] = None
    car_owner: Optional[InsPerson] = None
    city_code: Optional[str] = None
    insured: Optional[InsPerson] = None
    leads_id: Optional[str] = None
    out_biz_no: Optional[str] = None
