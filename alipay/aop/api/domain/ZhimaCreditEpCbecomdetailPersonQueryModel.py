#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpCbecomdetailPersonQueryModel(AlipayModel):
    auth_id: Optional[str] = None
    person_cert_no: Optional[str] = None
    person_cert_no_md_5: Optional[str] = None
    person_cert_no_sha_256: Optional[str] = None
    product_code: Optional[str] = None
