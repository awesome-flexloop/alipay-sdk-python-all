#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderSelfitembillBatchqueryModel(AlipayModel):
    certificate_id: Optional[str] = None
    certificate_status: Optional[str] = None
    mini_app_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    serial_no: Optional[str] = None
    settle_status: Optional[str] = None
    settlement_date: Optional[str] = None
    verification_shop_id: Optional[str] = None
    verify_date: Optional[str] = None
