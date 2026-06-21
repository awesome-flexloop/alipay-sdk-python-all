#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiContractFileSaDTO import OpenApiContractFileSaDTO
from alipay.aop.api.domain.OpenApiPartnerSaDTO import OpenApiPartnerSaDTO
from alipay.aop.api.domain.OpenApiPersonSaDTO import OpenApiPersonSaDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdContractDetailCreateModel(AlipayModel):
    applicant: Optional[OpenApiPersonSaDTO] = None
    attach_files: Optional[List[OpenApiContractFileSaDTO]] = None
    business: Optional[str] = None
    business_scene: Optional[str] = None
    contract_desc: Optional[str] = None
    contract_files: Optional[List[OpenApiContractFileSaDTO]] = None
    contract_name: Optional[str] = None
    detail_url: Optional[str] = None
    finance_people: Optional[List[OpenApiPersonSaDTO]] = None
    legal_people: Optional[List[OpenApiPersonSaDTO]] = None
    negotiators: Optional[List[OpenApiPersonSaDTO]] = None
    opposite_parts: Optional[List[OpenApiPartnerSaDTO]] = None
    ou_data_relationship: Optional[str] = None
    our_parts: Optional[List[OpenApiPartnerSaDTO]] = None
    owners: Optional[List[OpenApiPersonSaDTO]] = None
    source_system_id: Optional[str] = None
    template_files: Optional[List[OpenApiContractFileSaDTO]] = None
    tenant: Optional[str] = None
    voucher_id: Optional[str] = None
