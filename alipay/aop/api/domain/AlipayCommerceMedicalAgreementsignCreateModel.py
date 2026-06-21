#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgreementTemplate import AgreementTemplate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalAgreementsignCreateModel(AlipayModel):
    agreement_signing_time: Optional[str] = None
    agreement_template_list: Optional[List[AgreementTemplate]] = None
    app_code: Optional[str] = None
    doctor_id: Optional[str] = None
    signing_alipay_user_id: Optional[str] = None
    signing_cert_no: Optional[str] = None
    signing_name: Optional[str] = None
    signing_phone_no: Optional[str] = None
