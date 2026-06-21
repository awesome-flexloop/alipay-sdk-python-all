#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Attach import Attach
from alipay.aop.api.domain.People import People
from alipay.aop.api.domain.RiskPartnerDTO import RiskPartnerDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdContractRiskCreateModel(AlipayModel):
    attach: Optional[Attach] = None
    business_id: Optional[str] = None
    business_line: Optional[str] = None
    file_url: Optional[str] = None
    invoice_type_list: Optional[str] = None
    operator: Optional[People] = None
    payment_account_list: Optional[str] = None
    risk_partner_a_list: Optional[List[RiskPartnerDTO]] = None
    risk_partner_b_list: Optional[List[RiskPartnerDTO]] = None
    risk_types: Optional[str] = None
    source_system_id: Optional[str] = None
    tenant: Optional[str] = None
