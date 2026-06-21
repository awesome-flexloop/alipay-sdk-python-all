#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPayafteruseCreditagreementSignModel(AlipayModel):
    cancel_back_link: Optional[str] = None
    category_id: Optional[str] = None
    external_logon_id: Optional[str] = None
    extra_param: Optional[str] = None
    out_agreement_no: Optional[str] = None
    product_code: Optional[str] = None
    return_back_link: Optional[str] = None
    zm_service_id: Optional[str] = None
