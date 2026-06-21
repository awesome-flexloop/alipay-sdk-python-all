#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ModifyQuotaDetails import ModifyQuotaDetails
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgreementQuotaModifyList(AlipayModel):
    agreement_no: Optional[str] = None
    quota_details: Optional[List[ModifyQuotaDetails]] = None
