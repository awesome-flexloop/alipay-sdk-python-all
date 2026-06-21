#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceFundBindCreateModel(AlipayModel):
    bank_card_no: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    expire_time: Optional[str] = None
    out_bind_no: Optional[str] = None
    real_name: Optional[str] = None
    redirect_url: Optional[str] = None
