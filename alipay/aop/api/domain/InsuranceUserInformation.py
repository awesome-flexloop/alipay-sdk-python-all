#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsuranceUserInformation(AlipayModel):
    binded_mobile: Optional[str] = None
    cert_no: Optional[str] = None
    cert_no_flag: Optional[str] = None
    cert_type: Optional[str] = None
    open_id: Optional[str] = None
    relation_type: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
