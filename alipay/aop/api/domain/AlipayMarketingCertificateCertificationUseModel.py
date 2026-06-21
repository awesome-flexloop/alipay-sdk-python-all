#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CertificateUseInfo import CertificateUseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCertificateCertificationUseModel(AlipayModel):
    biz_dt: Optional[str] = None
    certificate_use_info_list: Optional[List[CertificateUseInfo]] = None
    code: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_order_id: Optional[str] = None
    shop_id: Optional[str] = None
    use_account: Optional[str] = None
    user_id: Optional[str] = None
