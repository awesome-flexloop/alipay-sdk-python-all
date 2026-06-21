#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ReferenceId import ReferenceId
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinSaasAgreementSignModel(AlipayModel):
    entity_type: Optional[str] = None
    legal_person_cert_no: Optional[str] = None
    legal_person_name: Optional[str] = None
    name: Optional[str] = None
    out_member_id: Optional[ReferenceId] = None
    platform_member_id: Optional[str] = None
    unified_social_credit_code: Optional[str] = None
