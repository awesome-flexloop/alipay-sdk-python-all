#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringItemlistQueryModel(AlipayModel):
    auth_code: Optional[str] = None
    item_status: Optional[str] = None
    operator_type: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    request_id: Optional[str] = None
