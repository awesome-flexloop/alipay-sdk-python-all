#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceYuntaskTransferBatchqueryModel(AlipayModel):
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    sign_user_id: Optional[str] = None
    trans_date_end: Optional[str] = None
    trans_date_start: Optional[str] = None
    type: Optional[str] = None
