#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantEntryBeneficiaryInfo(AlipayModel):
    beneficiary_cert_expired_date: Optional[str] = None
    beneficiary_cert_image: Optional[str] = None
    beneficiary_cert_image_back: Optional[str] = None
    beneficiary_cert_no: Optional[str] = None
    beneficiary_cert_type: Optional[str] = None
    beneficiary_name: Optional[str] = None
    expired_date_is_long_term: Optional[str] = None
