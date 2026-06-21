#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceUserAuthQueryModel(AlipayModel):
    mobile_phone: Optional[str] = None
    redirect_url: Optional[str] = None
    source_tag: Optional[str] = None
    user_email: Optional[str] = None
