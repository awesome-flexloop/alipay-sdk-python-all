#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpAuthContent(AlipayModel):
    credit_level: Optional[str] = None
    ep_auth_no: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    legal_person_cert_no: Optional[str] = None
    legal_person_name: Optional[str] = None
