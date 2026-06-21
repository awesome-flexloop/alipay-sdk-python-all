#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantEntryLegalInfo(AlipayModel):
    expired_date_is_long_term: Optional[str] = None
    legal_cert_image: Optional[str] = None
    legal_cert_image_back: Optional[str] = None
    legal_cert_no: Optional[str] = None
    legal_cert_type: Optional[str] = None
    legal_expired_date: Optional[str] = None
    legal_name: Optional[str] = None
