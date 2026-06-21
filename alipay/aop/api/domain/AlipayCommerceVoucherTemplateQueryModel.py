#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceVoucherTemplateQueryModel(AlipayModel):
    page: Optional[str] = None
    page_size: Optional[str] = None
    start_time: Optional[str] = None
    voucher_owner_id: Optional[str] = None
