#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinanceQuotationProtocolAuthorizeCheckModel(AlipayModel):
    open_id: Optional[str] = None
    protocol_type_list: Optional[str] = None
    sign_content_list: Optional[str] = None
    symbols: Optional[str] = None
    user_id: Optional[str] = None
