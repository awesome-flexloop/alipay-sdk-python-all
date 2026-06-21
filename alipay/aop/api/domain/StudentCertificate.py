#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StudentCertificate(AlipayModel):
    cert_category: Optional[str] = None
    cert_code: Optional[str] = None
    cert_name: Optional[str] = None
    cert_num: Optional[str] = None
    cert_type: Optional[str] = None
    desc: Optional[str] = None
    end_time: Optional[str] = None
    start_time: Optional[str] = None
    url: Optional[str] = None
    url_type: Optional[str] = None
