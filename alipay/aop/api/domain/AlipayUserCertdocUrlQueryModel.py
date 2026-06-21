#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertdocUrlQueryModel(AlipayModel):
    biz_type: Optional[str] = None
    cert_doc_type: Optional[str] = None
    city: Optional[str] = None
    url_type: Optional[str] = None
