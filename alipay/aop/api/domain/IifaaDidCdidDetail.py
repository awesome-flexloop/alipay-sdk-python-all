#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IifaaDidCdidDetail(AlipayModel):
    alter_code: Optional[str] = None
    cdid: Optional[str] = None
    cert_sign: Optional[str] = None
    vc_id: Optional[str] = None
