#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiContractFileSaDTO import OpenApiContractFileSaDTO
from alipay.aop.api.domain.OpenApiPartnerSaDTO import OpenApiPartnerSaDTO
from alipay.aop.api.domain.OpenApiPersonSaDTO import OpenApiPersonSaDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdContractBasicModifyModel(AlipayModel):
    append_attach_files: Optional[List[OpenApiContractFileSaDTO]] = None
    append_contract_files: Optional[List[OpenApiContractFileSaDTO]] = None
    applicant: Optional[OpenApiPersonSaDTO] = None
    business: Optional[str] = None
    business_scene: Optional[str] = None
    contract_code: Optional[str] = None
    contract_desc: Optional[str] = None
    contract_name: Optional[str] = None
    finance_people: Optional[List[OpenApiPersonSaDTO]] = None
    legal_people: Optional[List[OpenApiPersonSaDTO]] = None
    negotiators: Optional[List[OpenApiPersonSaDTO]] = None
    operator: Optional[str] = None
    opposite_parts: Optional[List[OpenApiPartnerSaDTO]] = None
    our_parts: Optional[List[OpenApiPartnerSaDTO]] = None
    owners: Optional[List[OpenApiPersonSaDTO]] = None
    source_system_id: Optional[str] = None
    tenant: Optional[str] = None
    update_id: Optional[str] = None
