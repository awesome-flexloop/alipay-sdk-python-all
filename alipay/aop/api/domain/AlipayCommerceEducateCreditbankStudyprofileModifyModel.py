#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreditBankCertificateExperience import CreditBankCertificateExperience
from alipay.aop.api.domain.CreditBankCredit import CreditBankCredit
from alipay.aop.api.domain.CreditBankTraining import CreditBankTraining
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateCreditbankStudyprofileModifyModel(AlipayModel):
    cb_id: Optional[str] = None
    certificate_experience: Optional[List[CreditBankCertificateExperience]] = None
    certificate_num: Optional[str] = None
    channel: Optional[str] = None
    credit: Optional[List[CreditBankCredit]] = None
    credit_num: Optional[str] = None
    training: Optional[List[CreditBankTraining]] = None
    training_num: Optional[str] = None
    user_id: Optional[str] = None
