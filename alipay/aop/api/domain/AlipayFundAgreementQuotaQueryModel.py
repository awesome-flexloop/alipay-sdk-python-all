#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundAgreementQuotaQueryModel(AlipayModel):
    agreement_no_list: Optional[str] = None
    biz_scene: Optional[str] = None
    product_code: Optional[str] = None
