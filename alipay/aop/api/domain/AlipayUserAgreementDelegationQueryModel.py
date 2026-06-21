#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAgreementDelegationQueryModel(AlipayModel):
    agreement_no: Optional[str] = None
    delegation_id: Optional[str] = None
    external_agreement_no: Optional[str] = None
    external_delegation_id: Optional[str] = None
