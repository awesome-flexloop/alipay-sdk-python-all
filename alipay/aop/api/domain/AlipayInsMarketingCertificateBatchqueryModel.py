#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsMarketingCertificateBatchqueryModel(AlipayModel):
    certificate_no: Optional[str] = None
    certificate_type: Optional[str] = None
    current_page_no: Optional[str] = None
    effect_time: Optional[str] = None
    inst_id: Optional[str] = None
    is_enabled: Optional[str] = None
    order_id: Optional[str] = None
    order_source: Optional[str] = None
    out_biz_no: Optional[str] = None
    owner_uid: Optional[str] = None
    page_size: Optional[str] = None
    status: Optional[str] = None
