#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerJobworthAuthenticationQueryModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    conn_key: Optional[str] = None
    identity_type: Optional[str] = None
    once_token: Optional[str] = None
    open_id: Optional[str] = None
    query_type: Optional[str] = None
    service_id: Optional[str] = None
    user_id: Optional[str] = None
