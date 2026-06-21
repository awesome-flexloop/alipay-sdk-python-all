#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantCertificateUseInfo import MerchantCertificateUseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardCertificationUseModel(AlipayModel):
    certificate_use_info_list: Optional[List[MerchantCertificateUseInfo]] = None
    shop_id: Optional[str] = None
