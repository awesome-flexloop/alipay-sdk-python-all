#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IsvLogisticsInfo import IsvLogisticsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantWeikeInvoiceNotifyModel(AlipayModel):
    apply_id: Optional[str] = None
    feedback_code: Optional[str] = None
    feedback_msg: Optional[str] = None
    feedback_result: Optional[str] = None
    invoice_kind: Optional[str] = None
    logistics_info: Optional[List[IsvLogisticsInfo]] = None
