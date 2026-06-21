#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcConsumeDetailQueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    ant_shop_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    pay_no: Optional[str] = None
    query_options: Optional[str] = None
