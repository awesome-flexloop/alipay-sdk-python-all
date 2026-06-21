#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommercializationCertificateInfo import CommercializationCertificateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarCommercializationOrderRefundModel(AlipayModel):
    open_id: Optional[str] = None
    out_order_id: Optional[str] = None
    out_refund_no: Optional[str] = None
    refund_certificate_list: Optional[List[CommercializationCertificateInfo]] = None
    refund_reason: Optional[str] = None
    user_id: Optional[str] = None
