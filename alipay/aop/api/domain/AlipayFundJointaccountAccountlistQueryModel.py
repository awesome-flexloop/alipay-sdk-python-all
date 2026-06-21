#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountAccountlistQueryModel(AlipayModel):
    agreement_no: Optional[str] = None
    biz_scene: Optional[str] = None
    index_type: Optional[str] = None
    product_code: Optional[str] = None
