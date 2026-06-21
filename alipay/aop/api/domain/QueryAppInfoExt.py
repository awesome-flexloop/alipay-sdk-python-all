#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryAppInfoExt(AlipayModel):
    app_name: Optional[str] = None
    app_number: Optional[str] = None
    application_type: Optional[str] = None
    callback_url: Optional[str] = None
    charset_type: Optional[str] = None
    dev_id: Optional[str] = None
    gateway_url: Optional[str] = None
    package_code_set: Optional[str] = None
    pid: Optional[str] = None
    signature_type: Optional[str] = None
    status: Optional[str] = None
    use_encrypt: Optional[str] = None
