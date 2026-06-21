#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCertificateCertificationBatchqueryModel(AlipayModel):
    certificate_id_list: Optional[str] = None
    code_list: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    user_id: Optional[str] = None
