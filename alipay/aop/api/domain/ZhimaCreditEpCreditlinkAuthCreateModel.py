#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreditLinkAgreementInfo import CreditLinkAgreementInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpCreditlinkAuthCreateModel(AlipayModel):
    agreement_info_list: Optional[List[CreditLinkAgreementInfo]] = None
    auth_merchant_id: Optional[str] = None
    authorization_expire_time: Optional[str] = None
    cognizant_cert_no: Optional[str] = None
    cognizant_mobile: Optional[str] = None
    cognizant_name: Optional[str] = None
    data_type: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    link_type: Optional[str] = None
    merchant_request_id: Optional[str] = None
    product_code: Optional[str] = None
