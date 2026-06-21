#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantShopcodeApplyorderBatchqueryModel(AlipayModel):
    apply_ids: Optional[str] = None
    end_time: Optional[str] = None
    merchant_login_ids: Optional[str] = None
    operator_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    request_ids: Optional[str] = None
    smids: Optional[str] = None
    start_time: Optional[str] = None
