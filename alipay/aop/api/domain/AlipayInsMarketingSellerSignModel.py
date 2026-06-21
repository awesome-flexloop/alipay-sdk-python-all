#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsPerson import InsPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsMarketingSellerSignModel(AlipayModel):
    out_biz_no: Optional[str] = None
    prod_code: Optional[str] = None
    seller: Optional[InsPerson] = None
    sign_alipay_id: Optional[str] = None
