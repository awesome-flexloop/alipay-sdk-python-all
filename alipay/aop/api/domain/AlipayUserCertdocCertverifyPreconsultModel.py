#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertdocCertverifyPreconsultModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    ext_info: Optional[str] = None
    logon_id: Optional[str] = None
    mobile: Optional[str] = None
    user_name: Optional[str] = None
