#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCertificateCertificationRefundModel(AlipayModel):
    biz_dt: Optional[str] = None
    code: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    use_order_no_list: Optional[str] = None
    user_id: Optional[str] = None
