#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BankcardExtInfo import BankcardExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Participant(AlipayModel):
    bankcard_ext_info: Optional[BankcardExtInfo] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    ext_info: Optional[str] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    merchant_user_info: Optional[str] = None
    name: Optional[str] = None
