#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PayConfig import PayConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateMultideductTokenApplyModel(AlipayModel):
    biz_code: Optional[str] = None
    operation_type: Optional[str] = None
    parent_phone: Optional[str] = None
    pay_config: Optional[PayConfig] = None
    query_asset: Optional[str] = None
    school_code: Optional[str] = None
    user_cert_no: Optional[str] = None
    user_cert_type: Optional[str] = None
    user_name: Optional[str] = None
    user_unique_id: Optional[str] = None
