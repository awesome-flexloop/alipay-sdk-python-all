#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupPurchaseCertificateInfo(AlipayModel):
    legal_back_pic: Optional[str] = None
    legal_end_time: Optional[str] = None
    legal_front_pic: Optional[str] = None
    legal_name: Optional[str] = None
    legal_no: Optional[str] = None
